"""Conventional pilot controls. No fitted production path or numerical predictors."""

import json
import math
from collections import Counter

from .annotation import Coordinate, annotate, axes
from .match import lexical, normalize
from .solver import solve


def admissible(a: Coordinate, b: Coordinate) -> bool:
    return (
        a.dataset == b.dataset
        and a.frequency == b.frequency
        and a.unit == b.unit
        and a.geo == b.geo
        and a.adjustment == b.adjustment
        and a.quarter == b.quarter
    )


def lexical_channels(left: str, right: str, n: int):
    # Exactly two distinct document roles, repeated once per quarter per side.
    x, y = normalize(left), normalize(right)

    def overlap(p: set, q: set):
        return round(10000 * len(p & q) / max(1, len(p | q)))

    a, b = Counter(x.split()), Counter(y.split())
    terms = sorted(a.keys() | b.keys())
    weights = [
        1 + math.log((2 * n + 1) / (1 + n * ((k in a) + (k in b)))) for k in terms
    ]
    v, w = (
        [freq[k] * idf for k, idf in zip(terms, weights, strict=True)]
        for freq in (a, b)
    )
    denom = math.hypot(*v) * math.hypot(*w)
    return {
        "lexical": lexical(left, right),
        "tokens": overlap(set(a), set(b)),
        "trigrams": overlap(
            {x[i : i + 3] for i in range(len(x) - 2)},
            {y[i : i + 3] for i in range(len(y) - 2)},
        ),
        "tfidf": round(10000 * math.sumprod(v, w) / denom) if denom else 0,
        "frequency": round(10000 / n) if x == y and x else 0,
    }


def outcome(matrix: list[list[int]], truth: tuple[int, ...]):
    optimum, support = solve(matrix)
    answers = [v[0] if len(v) == 1 and v[0] >= 0 else None for v in support]
    n = len(support)
    correct = sum(k == j for k, j in zip(answers, truth, strict=True))
    held = answers.count(None)
    return {
        "n": n,
        "correct": correct,
        "wrong": n - correct - held,
        "held": held,
        "ambiguous": sum(len(v) > 1 for v in support),
        "coverage": (n - held) / n,
        "objective": optimum,
        "positive_edges": sum(s > 0 for row in matrix for s in row),
        "candidate_recall": sum(matrix[i][j] > 0 for i, j in enumerate(truth)) / n,
    }


def controls(raw: bytes):
    old, new = axes(raw)
    reference = annotate(old, new)
    truth = tuple(x["right"] for x in reference["labels"])
    d = json.loads(raw)
    a, b = (
        " ".join([d["title"], *(fields[k] for k in ("geo", "unit", "freq", "s_adj"))])
        for fields in d["dimensions"]
    )
    label = lexical_channels(a, b, len(old))
    mask = [[int(admissible(x, y)) for y in new] for x in old]
    tables = {
        k: [[value * m for m in row] for row in mask] for k, value in label.items()
    }
    tables["coordinate"] = [[10000 * int(x == y) for y in new] for x in old]
    tables["metadata"] = [[10000 * m * int(a == b) for m in row] for row in mask]
    tables["period"] = [[10000 * int(x.quarter == y.quarter) for y in new] for x in old]
    tables["combined"] = [
        [m * round((label["tfidf"] + label["lexical"] + 20000) / 4) for m in row]
        for row in mask
    ]
    return {
        "candidate_pairs": len(old) * len(new),
        "eligible": sum(map(sum, mask)),
        "excluded": sum(1 - v for row in mask for v in row),
        "controls": {name: outcome(table, truth) for name, table in tables.items()},
        "without_period": {
            name: outcome([[score] * len(new) for _ in old], truth)
            for name, score in label.items()
        },
        "label_points": label,
    }


def eligibility(report: dict) -> dict:
    """Explain the closed pilot gate. No path here grants a fit."""
    from .intake import require

    reference = report["controls"]["coordinate"]
    counts = [reference[k] for k in ("correct", "wrong", "held")]
    require(
        reference["n"] == 22
        and all(type(c) is int and c >= 0 for c in counts)
        and sum(counts) == 22,
        "baseline",
    )
    room = 22 - counts[0]
    blocks = ["no_semantic_labels", "one_series", "no_disjoint_groups"]
    if not room:
        blocks.append("no_residual")
    return {
        "headroom": room,
        "blocks": blocks,
        "fit_allowed": False,
        "qualified_models": [],
    }


def verify_optimizer(old: tuple[Coordinate, ...], new: tuple[Coordinate, ...]):
    """Audit the complete disjoint coordinate graph and loss of every edge."""
    from .intake import Fault, require
    from .lifecycle import Registry
    from .match import assign
    from .solver import sensitivity

    require(
        len(old) == len(new) == len(set(old)) == 22 and set(old) == set(new),
        "pilot_keys",
    )
    matrix = [[10000 * admissible(a, b) for b in new] for a in old]
    targets = [new.index(a) for a in old]
    value, plans = solve(matrix)
    require(
        value == 220000 and plans == tuple((i,) for i in targets), "coordinate_plan"
    )
    blocks = 0
    for start in range(0, len(old), 8):
        sub = [row[start : start + 8] for row in matrix if any(row[start : start + 8])]
        require(solve(sub) == assign(sub), "oracle")
        blocks += 1
    for i, j in enumerate(targets):
        require(sensitivity(matrix, i)["global_gap"] == 10000, "gap")
        missing = [r.copy() for r in matrix]
        missing[i][j] = 0
        loss, options = solve(missing)
        require(
            loss == value - 10000 and options == plans[:i] + ((-1,),) + plans[i + 1 :],
            "forced",
        )
    registry = Registry()
    denied = []
    for name in ("e6", "point", "pair", "linear", "neural"):
        try:
            registry.select(name)
        except Fault as exc:
            require(
                str(exc) == "not_qualified" and registry.active == "cascade",
                "promotion",
            )
            denied.append(name)
    registry.select("id")
    registry.rollback()
    require(len(denied) == 5 and registry.active == "cascade", "isolation")
    return {
        "oracle_blocks": blocks,
        "deletions": len(targets),
        "held_after_one_loss": 1,
        "denied": denied,
        "active": registry.active,
        "learned_enabled": False,
    }
