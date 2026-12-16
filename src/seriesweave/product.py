"""Bounded offline scenario. Each invocation owns a fresh scratch directory."""

import json
import sqlite3
import sys
import tempfile
from contextlib import ExitStack, closing
from dataclasses import asdict
from pathlib import Path

from .history import Timeline, impact
from .impact import compare
from .intake import Fault, Snapshot, drift, require, worker
from .ledger import Authority, Ledger, connect
from .match import Field, reconcile


def matching(a: Snapshot, b: Snapshot):
    def fields(s: Snapshot, short: bool):
        return [
            Field(
                f.region.lower()[:1] if short else f.region.lower(),
                f.region + " " + s.measure,
                unit=f.unit,
                period=s.period,
                definition=s.measure,
            )
            for f in s.facts
        ]

    mapping = reconcile(fields(b, True), fields(a, False))
    require(
        len(mapping) == len(a.facts)
        and all(
            d.target and d.target == f.region.lower()
            for d, f in zip(
                mapping, sorted(b.facts, key=lambda f: f.region), strict=True
            )
        ),
        "mapping_hold",
    )
    tie = reconcile(
        [Field("new", "Orders")], [Field("a", "Orders"), Field("b", "Orders")]
    )[0]
    return {
        "mapping": [asdict(d) for d in mapping],
        "tie": asdict(tie),
        "policy": "cascade, E/W template, positive over 7000 bp, one-to-one",
    }


def history(a: Snapshot, b: Snapshot, c: Snapshot):
    h = Timeline().append(a, 1).append(c, 2).append(b, 3)

    def key(s: Snapshot | None) -> str:
        if s is None:
            raise Fault("unknown_edition")
        return s.key

    from datetime import date

    return {
        "receipt": [key(h.asof(i)) for i in range(1, 4)],
        "release_at_end": key(h.published(c.release, 3)),
        "feb4_known_after_two": key(h.published(date(2026, 2, 4), 2)),
        "feb4_known_after_three": key(h.published(date(2026, 2, 4), 3)),
    }


def recover(snaps: tuple[Snapshot, ...]):
    def interrupt(step: str):
        if step == "history":
            raise InterruptedError

    with tempfile.TemporaryDirectory() as folder, ExitStack() as ctx:
        auth = Authority()

        def book(name: str):
            return Ledger(
                ctx.enter_context(closing(connect(Path(folder).resolve(), name))), auth
            )

        live = book("live")
        for i, snap in enumerate(snaps, 1):
            live.receive(snap, i)
        live.commit(live.preview("A", "first", "nonce1", 20), 4)
        ticket = live.preview("B", "second", "nonce2", 20)
        try:
            live.commit(ticket, 5, interrupt)
        except InterruptedError:
            after = live.verify()
        else:
            raise Fault("fault_not_observed")
        require(after == 1 and live.read(1) == snaps[0], "partial_write")
        seq = live.commit(ticket, 6)
        retry = live.commit(ticket, 7)
        require(
            seq == retry == 2 and live.deliver(1) and live.deliver(2), "retry_error"
        )
        saved = book("backup")
        point = live.backup(saved)
        restored = book("restore")
        saved.restore(restored, point)
        try:
            live.verify()
        except Fault as exc:
            require(str(exc) == "closed", "unexpected_error")
        else:
            raise Fault("fence_error")
        versions = [restored.read(i) for i in range(1, restored.verify() + 1)]
        require(
            versions == [snaps[0], snaps[-1]] and not restored.deliver(2),
            "restore_mismatch",
        )
        return {
            "after_fault": after,
            "retry": retry,
            "restored": [s.key for s in versions],
            "fenced": True,
            "root": point[1],
            "duplicate_delivery": False,
        }


def scenario(command: str) -> dict[str, object]:
    if command == "flagship":
        from .flagship import demonstrate

        return demonstrate()
    if command == "evaluate":
        from .learning import run

        return run()
    a, c, b = snaps = tuple(worker(k) for k in "ACB")
    results: dict[str, object] = {}

    def want(name: str):
        return command in ("walkthrough", name)

    if want("ingest"):
        results["ingest"] = {"arrival": [s.key for s in snaps], "schema": drift(a, b)}
    if want("provenance"):
        results["provenance"] = {
            s.key: {
                "sha256": s.digest,
                "publisher": s.publisher,
                "release": s.release.isoformat(),
                "period": s.period,
                "spans": {f.region: [f.start, f.end] for f in s.facts},
            }
            for s in snaps
        }
    if want("history"):
        results["history"] = history(a, b, c)
    if command in ("match", "compare", "impact", "recovery", "walkthrough"):
        selection = matching(a, b)
        if want("match"):
            results["match"] = selection
        if want("compare"):
            report = compare(a.legacy(), b.legacy())
            results["compare"] = {"sha256": report.digest(), "report": asdict(report)}
        if want("impact") or want("recovery"):
            outputs = impact(a, b)
            if want("impact"):
                results["impact"] = [asdict(d) for d in outputs]
            if want("recovery"):
                require(
                    all(d.status in ("changed", "unchanged") for d in outputs),
                    "impact_hold",
                )
                results["recovery"] = recover(snaps)
    require(bool(results), "invalid_request")
    return results


def render(data: dict) -> str:
    if "timeline" in data:
        from .flagship import transcript

        return transcript(data)
    lines = ["SeriesWeave | fictional orders | private offline engineering"]
    if "metrics" in data:
        for name, row in data["metrics"].items():
            lines.append(
                f"{name:<16} correct {row['correct']:2}   wrong {row['wrong']:2}   holds {row['holds']:2}"
            )
        lines.append(f"Qualified {data['qualified']} | active route {data['default']}")
    if "ingest" in data:
        lines.append("Pinned arrivals " + " / ".join(data["ingest"]["arrival"]))
        for kind, items in data["ingest"]["schema"].items():
            lines.append(f"  {kind}  {', '.join(items)}")
    for k, r in data.get("provenance", {}).items():
        lines.append(
            f"{k}  {r['publisher']} {r['period']}  released {r['release']}  SHA-256 {r['sha256']}"
        )
        lines.append(
            "  byte spans  "
            + "  ".join(f"{region} [{x},{y})" for region, (x, y) in r["spans"].items())
        )
    if "history" in data:
        h = data["history"]
        lines.append(
            f"Last receipt {h['receipt'][-1]} | latest release {h['release_at_end']}"
        )
        lines.append(
            f"Feb 4 view after two receipts {h['feb4_known_after_two']} | after three {h['feb4_known_after_three']}"
        )
    if "match" in data:
        m = data["match"]
        lines.append(m["policy"])
        for d in m["mapping"]:
            lines.append(
                f"  {d['source']} -> {d['target']} | {d['reason']} | {dict(d['scores'])[d['target']]} bp"
            )
        lines.append(
            f"Separate tie example | {m['tie']['status']} | {m['tie']['reason']}"
        )
    if "compare" in data:
        for row in data["compare"]["report"]["observations"]:
            lines.append(
                f"{row['name']}  {row['before']} -> {row['after']} items | {row['status']} ({row['delta']:+d})"
            )
    for e in data.get("impact", []):
        lines.append(
            f"{e['name']}  {e['before']} -> {e['after']} | reachable {e['reachable']} | {e['status']}"
        )
    if "recovery" in data:
        r = data["recovery"]
        lines.append(
            f"Failed write left head {r['after_fault']} | repeated commit returned {r['retry']}"
        )
        lines.append(
            f"Restored {' -> '.join(r['restored'])} | old writer fenced {r['fenced']} | duplicate delivery {r['duplicate_delivery']}"
        )
    return "\n".join(lines)


def execute(command: str, machine: bool) -> int:
    try:
        data = scenario(command)
        print(
            json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)
            if machine
            else render(data)
        )
        return 0
    except (Fault, sqlite3.Error, OSError) as exc:
        print(
            json.dumps(
                {
                    "error": str(exc)
                    if isinstance(exc, Fault)
                    else "storage_or_io_failure"
                }
            ),
            file=sys.stderr,
        )
        return 2
