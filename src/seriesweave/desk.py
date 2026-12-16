"""Edition review against fixed sources. Decisions never publish externally."""

import json
import re
import sqlite3
import time
from collections.abc import Callable
from contextlib import closing
from statistics import median

from .intake import digest, require
from .learning import encode
from .match import Field, explain_score, veto
from .series import DISTRICTS, SOURCES, Release, changes, compare, read
from .solver import sensitivity, solve


def mappings(a: Release, b: Release):
    labels = list(DISTRICTS)

    def column(name: str, revised: bool):
        # Grid's revised external labels collapse two districts into one description.
        ambiguous = b.source == "grid" and revised and name in ("Bank", "Cove")
        key = "source" + name if revised else name
        label = (
            "South"
            if ambiguous
            else "Harbor"
            if not revised and name == "Bank" and a.schema == "v1"
            else name
        )
        return Field(
            key,
            label,
            unit=a.unit,
            period="2026-H1",
            grain="district",
            definition=a.source,
            identifier="" if ambiguous else name,
        )

    left = [column(n, True) for n in labels]
    right = [column(n, False) for n in labels]

    def evaluate(x: Field, y: Field):
        reason = veto(x, y)
        if reason:
            return 0, reason
        if x.label == "South" and DISTRICTS[y.key] == "South":
            return 9000, "region"
        return explain_score(x, y, "cascade")

    explanations = [[evaluate(x, y) for y in right] for x in left]
    scores = [[value for value, _ in row] for row in explanations]
    utility = [[s - 7000 for s in row] for row in scores]
    optimum, options = solve(utility)
    rows = []
    for i, (x, choices) in enumerate(zip(left, options, strict=True)):
        gap = sensitivity(utility, i)
        target = gap["target"]
        rows.append(
            {
                "id": labels[i],
                "label": x.label,
                "target": labels[target] if target is not None else None,
                "status": "hold" if target is None else "matched",
                "evidence": "Parent region only"
                if not x.identifier
                else "Stable district ID",
                "optimal": [labels[j] if j >= 0 else None for j in choices],
                "scores": dict(zip(labels, scores[i], strict=True)),
                "rules": {
                    label: reason
                    for label, (_, reason) in zip(labels, explanations[i], strict=True)
                },
                "utility": optimum,
                "local_gap": gap["local_gap"],
                "global_gap": gap["global_gap"],
            }
        )
    return rows


def review(source: str, edition: int):
    require(
        type(source) is str
        and source in SOURCES
        and type(edition) is int
        and edition in (2, 3),
        "review",
    )
    a, b = read(source, edition - 1), read(source, edition)
    effects = compare(a, b)
    mapping = mappings(a, b)
    return {
        "source": source,
        "edition": edition,
        "meta": SOURCES[source],
        "schema": changes(a, b),
        "mappings": mapping,
        "effects": effects,
        "eligible": all(x["status"] == "matched" for x in mapping)
        and not any(x["issues"] for x in effects),
        "history": [
            {
                "published": x.published,
                "schema": x.schema,
                "hash": x.sha,
                "edition": i,
                "rows": len(x.rows),
            }
            for i in (1, 2, 3)
            for x in [read(source, i)]
        ],
    }


def view_seal(view: dict, data: dict) -> str:
    if "feedback" not in data:
        # Verify v0 events using their original representation.
        view = {
            **view,
            "mappings": [
                {k: v for k, v in m.items() if k != "rules"} for m in view["mappings"]
            ],
        }
    return digest(encode(view))


def validate(data: dict, pilot_sha: str | None = None):
    require(
        set(data) - {"feedback"}
        == {"source", "edition", "scope", "choice", "revision", "op"}
        and type(data["revision"]) is int
        and 0 <= data["revision"] < 64
        and all(type(data[k]) is str for k in ("op", "scope", "choice"))
        and bool(re.fullmatch("[a-zA-Z0-9_-]{1,48}", data["op"]))
        and data["choice"] in ("approve", "reject")
        and (data["source"] == "lumen" or data["scope"] in ("edition", *DISTRICTS)),
        "request",
    )
    if data["source"] == "lumen":
        from .alignment import validate_link

        return validate_link(data)
    if data["source"] == "eurostat":
        from .pilot import OUTPUT_SHA, SPECS

        feedback = data.get("feedback")
        require(
            pilot_sha == OUTPUT_SHA
            and data["edition"] == SPECS[-1].vintage
            and data["scope"] == "edition"
            and type(feedback) is dict
            and set(feedback) == {"view", "reason", "version"}
            and type(feedback["version"]) is int
            and feedback["version"] == 1
            and feedback["view"] == OUTPUT_SHA
            and feedback["reason"]
            == ("lineage" if data["choice"] == "approve" else "inconsistent"),
            "pilot_review",
        )
        return {
            "eligible": True,
            "report": OUTPUT_SHA,
            "purpose": "private_coordinate_review",
        }
    view = review(data["source"], data["edition"])
    if "feedback" in data:
        f = data["feedback"]
        require(
            type(f) is dict
            and set(f) == {"view", "reason", "version"}
            and type(f["version"]) is int
            and f["version"] == 1
            and f["view"] == digest(encode(view))
            and f["reason"]
            in ("identity", "lineage", "ambiguous", "inconsistent", "other")
            and (
                f["reason"] == "other"
                or (data["choice"] == "approve")
                == (f["reason"] in ("identity", "lineage"))
            ),
            "feedback",
        )
    return view


def check(data: dict, prior: list[dict], view: dict):
    require(data["revision"] == len(prior), "stale")
    if data["source"] == "lumen":
        from .alignment import check_link

        check_link(data, prior)
        return
    for old in prior:
        if (old["source"], old["edition"]) == (data["source"], data["edition"]):
            require(old["scope"] not in ("edition", data["scope"]), "already_decided")
            if data["scope"] == "edition" and data["choice"] == "approve":
                require(old["choice"] != "reject", "rejected_mapping")
    if data["choice"] == "approve":
        if data["scope"] == "edition":
            require(view["eligible"], "unresolved")
        else:
            require(
                any(m["id"] == data["scope"] and m["target"] for m in view["mappings"]),
                "unresolved",
            )


Checkpoint = tuple[int, str]


class Desk:
    def _require_idle(self) -> None:
        # executescript may implicitly commit pending work, and a failing
        # nested BEGIN inside a connection context rolls back its caller.
        require(not self.db.in_transaction, "transaction_active")
        require(getattr(self.db, "autocommit", None) is not True, "transaction_mode")

    def __init__(self, db: sqlite3.Connection, *, pilot_sha: str | None = None):
        self.db = db
        self._require_idle()
        self.pilot_sha = pilot_sha
        db.executescript("""
        PRAGMA trusted_schema=OFF;
        CREATE TABLE IF NOT EXISTS decisions(seq INTEGER PRIMARY KEY CHECK(seq BETWEEN 1 AND 64),
         op TEXT UNIQUE NOT NULL,body BLOB NOT NULL CHECK(length(body)<=2048),seal TEXT NOT NULL) STRICT;
        CREATE TABLE IF NOT EXISTS cursor_state(id INTEGER PRIMARY KEY CHECK(id=1),seq INTEGER NOT NULL,seal TEXT NOT NULL) STRICT;
        CREATE TRIGGER IF NOT EXISTS fixed BEFORE UPDATE ON decisions BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS kept BEFORE DELETE ON decisions BEGIN SELECT RAISE(ABORT,'immutable'); END;
        """)

    def _log(self) -> tuple[list[dict], str]:
        events: list[dict] = []
        previous = ""
        require(
            self.db.execute("PRAGMA quick_check").fetchone() == ("ok",), "integrity"
        )
        for seq, op, body, seal in self.db.execute(
            "SELECT seq,op,body,seal FROM decisions ORDER BY seq"
        ):
            require(
                seq == len(events) + 1
                and len(body) <= 2048
                and seal == digest(previous.encode() + body),
                "corrupt",
            )
            data = json.loads(body)
            require(
                type(data) is dict and encode(data) == body and data.get("op") == op,
                "corrupt",
            )
            signed = data.pop("review", None)
            view = validate(data, self.pilot_sha)
            require(signed == view_seal(view, data), "revision_changed")
            check(data, events, view)
            events.append(data)
            previous = seal
        require(
            self.db.execute("SELECT seq,seal FROM cursor_state").fetchall()
            == ([(len(events), previous)] if events else []),
            "cursor",
        )
        return events, previous

    def checkpoint(self) -> Checkpoint:
        self._require_idle()
        with self.db:
            self.db.execute("BEGIN")
            events, seal = self._log()
            return len(events), seal

    def log(self) -> list[dict]:
        self._require_idle()
        with self.db:
            self.db.execute("BEGIN")
            return self._log()[0]

    def record(self, data: dict, hook: Callable[[], None] = lambda: None) -> int:
        return self.record_at(data, None, hook)[0]

    def record_at(
        self,
        data: dict,
        expected: Checkpoint | None,
        hook: Callable[[], None] = lambda: None,
    ) -> tuple[int, Checkpoint]:
        """Check the optional witness under the write lock and return the committed head."""
        self._require_idle()
        view = validate(data, self.pilot_sha)
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            events, parent = self._log()
            head = (len(events), parent)
            require(expected is None or expected == head, "witness")
            for seq, event in enumerate(events, 1):
                if event["op"] == data["op"]:
                    require(event == data, "conflict")
                    return seq, head
            check(data, events, view)
            body = encode({**data, "review": view_seal(view, data)})
            seal = digest(parent.encode() + body)
            i = len(events) + 1
            self.db.execute(
                "INSERT INTO decisions VALUES(?,?,?,?)", (i, data["op"], body, seal)
            )
            hook()
            self.db.execute(
                "INSERT OR REPLACE INTO cursor_state VALUES(1,?,?)", (i, seal)
            )
        return i, (i, seal)

    def rehearse(self):
        events = self.log()

        def interrupt():
            raise InterruptedError

        with closing(sqlite3.connect(":memory:", isolation_level=None)) as copy:
            self.db.backup(copy)
            restored = Desk(copy, pilot_sha=self.pilot_sha)
            require(restored.log() == events, "backup")
            try:
                with copy:
                    copy.execute("BEGIN IMMEDIATE")
                    copy.execute("DELETE FROM cursor_state")
                    interrupt()
            except InterruptedError:
                require(restored.log() == events, "rollback")
            with closing(sqlite3.connect(":memory:", isolation_level=None)) as dest:
                copy.backup(dest)
                require(Desk(dest, pilot_sha=self.pilot_sha).log() == events, "restore")
        return {"count": len(events), "restored": True, "rollback": True}


def classification_evidence():
    """Separate fixed graph checks from latency measurements."""
    from .classify import compare_controls
    from .scale import decompose, workload

    a, b, w = workload(615, 651)
    cases = []
    for connected in (False, True):
        if connected:
            for i in range(20, len(a), 20):
                w[str(i - 1), str(i)] = 1
        result = decompose(a, b, w)
        cases.append(
            {
                "old": len(a),
                "new": len(b),
                "edges": len(w),
                "components": result.components,
                "solved": len(result.fit.loss),
                "held": len(result.held),
                "isolated": len(result.isolated_right),
                "objective": result.fit.value if result.complete else None,
            }
        )
    return {"cases": cases, "controls": compare_controls()}


def benchmark():
    from .scale import decompose, workload

    small = workload(20, 20)
    rows = []
    for name, fn in (
        ("Transit review", lambda: review("transit", 2)),
        ("Grid review", lambda: review("grid", 2)),
        (
            "50 × 50 assignment",
            lambda: solve(
                [[900 if i == j else 500 for j in range(50)] for i in range(50)]
            ),
        ),
        ("80-edge sensitivity", lambda: decompose(*small)),
    ):
        fn()
        times = []
        for _ in range(30):
            start = time.perf_counter_ns()
            fn()
            times.append((time.perf_counter_ns() - start) / 1e6)
        rows.append(
            {
                "name": name,
                "p50": median(times),
                "p95": sorted(times)[28],
                "max": max(times),
            }
        )
    rows[-1]["classification"] = classification_evidence()
    return rows
