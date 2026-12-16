"""Prospective private challenger evaluation. No model dispatch in product."""

import math
from dataclasses import replace
from statistics import mean

from .challenge import PINS, SEED, frozen
from .intake import digest, require
from .learning import Group, encode, fit_logit, sigmoid
from .match import Field, conventional, lexical, normalize, reconcile, score

CONTROLS = (*conventional, "combined", "strong", "weighted", "interaction")
LEARNERS = ("point", "pair")
CUTS = (7000, 8500, 9500)
FEATURES = (
    "identifier",
    "header",
    "description",
    "header_overlap",
    "description_overlap",
    "product",
    "present",
)


def features(a: Field, b: Field):
    def overlap(s, t):
        u, v = set(normalize(s).split()), set(normalize(t).split())
        return len(u & v) / max(1, len(u | v))

    h = lexical(a.label, b.label) / 10000
    seen = bool(a.description and b.description)
    d = lexical(a.description, b.description) / 10000 if seen else 0.0
    return (
        float(bool(a.identifier) and a.identifier == b.identifier),
        h,
        d,
        overlap(a.label, b.label),
        overlap(a.description, b.description),
        h * d,
        float(seen),
    )


def fit(data: list[Group]):
    point = []
    pair = []
    for g in data:
        for a in g.left:
            expected = g.truth[a.key]
            row = {b.key: features(a, b) for b in g.right}
            for k, x in row.items():
                point.append((x, int(k == expected)))
                if expected and k != expected:
                    diff = tuple(u - v for u, v in zip(row[expected], x, strict=True))
                    pair.extend([(diff, 1), (tuple(-v for v in diff), 0)])
    return {"point": fit_logit(point), "pair": fit_logit(pair)}


def value(a: Field, b: Field, route: str, weights: dict) -> int:
    if route in conventional:
        return score(a, b, route)
    if route == "combined":
        return lexical(a.label + " " + a.description, b.label + " " + b.description)
    f = features(a, b)
    i, h, d, j, k, p, seen = f
    if route == "strong":
        s = max(i, h, d)
    elif route == "weighted":
        s = max(i, 0.45 * h + 0.55 * d if seen else h)
    elif route == "interaction":
        s = max(
            i, (h + j) / 2 if not seen else max(d, 0.20 * (h + d + j + k) + 0.20 * p)
        )
    else:
        s = sigmoid(math.sumprod(weights[route], (1.0, *f)))
    return round(10000 * s)


def metrics(correct: int, wrong: int, truth: int, n: int):
    accepted = correct + wrong
    return {
        "n": n,
        "correct": correct,
        "wrong": wrong,
        "holds": n - accepted,
        "precision": correct / accepted if accepted else None,
        "recall": correct / truth,
        "f1": 2 * correct / (truth + accepted),
        "coverage": accepted / n,
        "risk": wrong / accepted if accepted else None,
        "false_ready_proxy": wrong / n,
    }


def reliability(points: list[tuple[float, int]]):
    bins = []
    ece = 0.0
    for i in range(5):
        rows = [(p, y) for p, y in points if min(int(p * 5), 4) == i]
        n = len(rows)
        hits = sum(y for _, y in rows)
        expected = sum(p for p, _ in rows)
        ece += abs(expected - hits)
        bins.append(
            {
                "n": n,
                "predicted": expected / n if n else None,
                "observed": hits / n if n else None,
                "smooth": (hits + 1) / (n + 2),
            }
        )
    return {
        "brier": mean((p - y) ** 2 for p, y in points),
        "ece": ece / len(points),
        "bins": bins,
    }


def tables(data: list[Group], route: str, weights: dict, mask=""):
    result = []
    for g in data:
        matrix = {}
        for a in g.left:
            source = (
                replace(a, identifier="")
                if mask == "id"
                else replace(a, description="")
                if mask == "desc"
                else a
            )
            for b in g.right:
                matrix[a.key, b.key] = value(source, b, route, weights)
        result.append((g, matrix))
    return result


def edges(rows):
    return [
        (p / 10000, int(g.truth[a] == b)) for g, m in rows for (a, b), p in m.items()
    ]


def policy(rows, cutoff: int, rank=False):
    ledger = []
    correct = wrong = absent = truth = 0
    for g, matrix in rows:

        def lookup(a: Field, b: Field, m=matrix):
            return m[a.key, b.key]

        for d in reconcile(
            g.left, g.right, scorer=lookup, cutoff=cutoff, rank_only=rank
        ):
            require(not d.vetoes and len(d.scores) == len(g.right), "opportunity")
            expected = g.truth[d.source]
            truth += int(expected is not None)
            if d.target is not None:
                correct += int(d.target == expected)
                wrong += int(d.target != expected)
                absent += int(expected is None)
            ledger.append(
                [g.publisher, d.source, d.target, expected, d.status, d.scores]
            )
    return {
        **metrics(correct, wrong, truth, len(ledger)),
        "absent_errors": absent,
    }, ledger


def prepare():
    blocks = frozen()
    weights = fit(blocks["fit"])
    calibration = {}
    cuts = {}
    keys = {}
    validation = {}
    for name in (*CONTROLS, *LEARNERS):
        calibration[name] = reliability(
            edges(tables(blocks["calibrate"], name, weights))
        )
        opts = {}
        rows = tables(blocks["select"], name, weights)
        for c in CUTS:
            r, _ = policy(rows, c)
            validation[f"{name}-{c}"] = r
            opts[c] = (r["wrong"], -r["correct"], -c)
        cuts[name] = min(CUTS, key=lambda c: opts[c])
        keys[name] = min(opts.values())
    return {
        "version": 1,
        "seed": SEED,
        "features": FEATURES,
        "pins": PINS,
        "weights": weights,
        "cuts": cuts,
        "calibration": calibration,
        "validation": validation,
        "winner": min(LEARNERS, key=lambda k: keys[k]),
        "control": min(CONTROLS, key=lambda k: keys[k]),
    }


def assess(data: list[Group], name: str, plan: dict, mask=""):
    rows = tables(data, name, plan["weights"], mask)
    c = plan["cuts"][name]
    r, ledger = policy(rows, c)
    raw = edges(rows)
    bins = plan["calibration"][name]["bins"]
    adjusted = [(bins[min(int(p * 5), 4)]["smooth"], y) for p, y in raw]
    return {
        "policy": r,
        "ledger": ledger,
        "rank": policy(rows, c, True)[0],
        "raw": reliability(raw),
        "calibrated": reliability(adjusted),
        "risk_coverage": [policy(rows, k)[0] for k in CUTS],
    }


def evaluate(plan: dict, expected: str):
    require(digest(encode(plan)) == expected, "policy_drift")
    data = frozen()["final"]
    reports = {name: assess(data, name, plan) for name in (*CONTROLS, *LEARNERS)}
    name = plan["winner"]
    for mask in ("id", "desc"):
        reports["no_" + mask] = assess(data, name, plan, mask)
    best = reports[name]
    ref = reports[plan["control"]]
    row = best["policy"]
    gates = {
        "errors": row["wrong"] == 0,
        "absent": row["absent_errors"] == 0,
        "gain": row["correct"]
        >= 3
        + max(reports[k]["policy"]["correct"] for k in (*CONTROLS, "no_id", "no_desc")),
        "rank": best["rank"]["correct"]
        > max(reports[k]["rank"]["correct"] for k in CONTROLS),
        "coverage": row["coverage"] >= ref["policy"]["coverage"],
        "brier": best["calibrated"]["brier"] <= ref["calibrated"]["brier"],
        "decisions": best == assess(data, name, plan),
    }
    return {
        "plan": expected,
        "winner": name,
        "control": plan["control"],
        "reports": reports,
        "gates": gates,
        "eligible": all(gates.values()),
        "active": "cascade",
    }
