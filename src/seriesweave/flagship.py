"""Scripted review of authored publishers. Uses the same decisions as the UI."""

import tempfile
from contextlib import closing
from pathlib import Path

from .desk import Desk, review
from .intake import Fault, digest, require
from .learning import encode
from .ledger import connect
from .lifecycle import summary


def demonstrate():
    transit = review("transit", 2)
    grid = review("grid", 2)

    def fail():
        raise InterruptedError

    with (
        tempfile.TemporaryDirectory() as folder,
        closing(connect(Path(folder).resolve())) as db,
    ):
        book = Desk(db)
        first = {
            "source": "transit",
            "edition": 2,
            "revision": 0,
            "op": "approved",
            "scope": "edition",
            "choice": "approve",
            "feedback": {
                "version": 1,
                "reason": "lineage",
                "view": digest(encode(transit)),
            },
        }
        second = {
            **first,
            "source": "grid",
            "revision": 1,
            "op": "held",
            "feedback": {
                "version": 1,
                "reason": "lineage",
                "view": digest(encode(grid)),
            },
        }
        try:
            book.record(first, fail)
        except InterruptedError:
            require(not book.log(), "partial")
        else:
            raise Fault("injection")
        require(book.record(first) == book.record(first) == 1, "retry")
        try:
            book.record(second)
        except Fault as exc:
            require(str(exc) == "unresolved", "unexpected_hold")
        else:
            raise Fault("approval_bypass")
        book.record(
            {
                **second,
                "choice": "reject",
                "feedback": {**second["feedback"], "reason": "ambiguous"},
            }
        )
        recovery = book.rehearse()
        events = book.log()
    models = summary()
    require(models["available"] and models["active"] == "cascade", "lifecycle")
    return {
        "schema": transit["schema"],
        "timeline": transit["history"],
        "network": transit["effects"][-1],
        "changes": [
            e
            for e in transit["effects"]
            if e["status"] == "changed" and not e["children"]
        ],
        "holds": sum(x["status"] == "hold" for x in grid["mappings"]),
        "mappings": grid["mappings"],
        "decisions": [e["choice"] for e in events],
        "feedback": [e["feedback"] for e in events],
        "residual": models["residual"],
        "rollback": True,
        "recovery": recovery,
        "model": {k: models[k] for k in ("active", "events", "status", "artifact")},
    }


def transcript(r: dict) -> str:
    network = r["network"]
    comparison = "Residual report unavailable | deterministic only"
    if r["residual"]:
        rows = r["residual"]["summary"]
        comparison = (
            "Synthetic correct / "
            + str(r["residual"]["base"]["n"])
            + " | "
            + " | ".join(
                f"{name} {s['actions']['correct']} ({s['status']})"
                for name, s in sorted(rows.items())
            )
        )
    return "\n".join(
        [
            "SeriesWeave | scripted private review | fictional data",
            "Halcyon Transit | " + " → ".join(v["published"] for v in r["timeline"]),
            "Schema | "
            + ", ".join([*r["schema"]["renamed"], *r["schema"]["classification"]]),
            *[
                f"{x['period']} {x['name']} | {x['before']} → {x['after']} trips"
                for x in r["changes"]
            ],
            f"{network['period']} Network | {network['before']} → {network['after']} | reachable {network['reachable']} | {network['status']}",
            f"Arden Grid | {r['holds']} unresolved fields | approval blocked",
            "Decisions | " + " / ".join(r["decisions"]),
            "Review reasons | " + " / ".join(f["reason"] for f in r["feedback"]),
            comparison,
            f"Interrupted write rolled back {r['rollback']} | {r['recovery']['count']} decisions restored",
            f"Pointwise {r['model']['status']['point']} | pairwise {r['model']['status']['pair']} | active {r['model']['active']}",
        ]
    )
