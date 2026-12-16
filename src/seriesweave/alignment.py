"""Rebuild each Lumen review from evidence and a verified journal prefix."""

from dataclasses import asdict

from .classify import CUT, fixture, inventory, scores
from .intake import digest, require
from .learning import encode
from .scale import decompose


def snapshot(events: list[dict], at: int | None = None):
    revision = len(events) if at is None else at
    require(type(revision) is int and 0 <= revision <= len(events) <= 64, "revision")
    old, new = fixture()
    features = scores(old, new)
    decisions = {
        d["scope"]: d["choice"] for d in events[:revision] if d["source"] == "lumen"
    }
    ids = {e: "-".join(e) for e in features}
    active = {
        e: r["blend"] - CUT
        for e, r in features.items()
        if decisions.get(ids[e]) != "reject"
    }
    locked = frozenset(e for e in active if decisions.get(ids[e]) == "approve")
    result = decompose(
        {k: n.capacity for k, n in inventory(old).items()},
        {k: n.capacity for k, n in inventory(new).items()},
        active,
        locked,
    )
    require(result.complete, "review_hold")
    fit = result.fit
    rows = []
    for e, parts in sorted(
        features.items(), key=lambda p: (p[0][0], -p[1]["blend"], p[0][1])
    ):
        loss = fit.loss.get(e)
        state = decisions.get(ids[e])
        if state is None:
            if loss is None:
                state = "blocked"
            elif loss == 0:
                state = "tie"
            elif e in fit.chosen:
                state = "proposed"
            else:
                state = "alternative"
        rows.append(
            {
                "id": ids[e],
                "source": e[0],
                "target": e[1],
                "scores": parts,
                "loss": loss,
                "state": state,
            }
        )
    body = {
        "old": [asdict(n) for n in old],
        "new": [asdict(n) for n in new],
        "rows": rows,
        "version": "Lumen v1",
        "cut": CUT,
        "value": fit.value,
        "revision": revision,
    }
    return {**body, "view": digest(encode(body)), "latest": len(events)}


def validate_link(data: dict):
    f = data.get("feedback")
    require(
        type(data["edition"]) is int
        and data["edition"] == 2
        and type(f) is dict
        and set(f) == {"version", "reason", "view"}
        and type(f["version"]) is int
        and f["version"] == 1
        and type(f["view"]) is str
        and f["reason"]
        == ("identity" if data["choice"] == "approve" else "inconsistent"),
        "feedback",
    )
    return {"version": "Lumen v1", "snapshot": data["feedback"]["view"]}


def check_link(data: dict, prior: list[dict]):
    view = snapshot(prior)
    require(data["feedback"]["view"] == view["view"], "revision_changed")
    require(
        any(
            r["id"] == data["scope"]
            and r["state"] in ("tie", "proposed", "alternative")
            for r in view["rows"]
        ),
        "unavailable",
    )
    # Validate feasibility before committing, including manually chosen alternatives.
    snapshot([*prior, data])
