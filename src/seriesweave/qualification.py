"""Offline residual evaluation. No dependency from the serving path."""

import math
from collections.abc import Callable
from dataclasses import dataclass

from .experiment import CUTS, metrics, reliability
from .intake import digest, require
from .learning import Group, encode, fit_logit, sigmoid
from .match import veto
from .residual import PINS, SEED, design, dictionary, panels, split
from .solver import solve

Vector = tuple[float, ...]
Scorer = Callable[[Vector], float]
CONTROLS: dict[str, Scorer] = {
    "lexical": lambda x: max(x[0], x[1], x[6]),
    "lookup": lambda x: x[2],
    "balanced": lambda x: (x[2] + x[1]) / 2 if x[5] else x[2],
    "maximum": lambda x: max(x[0], x[1], x[2], x[6]),
    "agreement": lambda x: x[3] if x[5] else x[2],
}


@dataclass
class Query:
    group: Group
    fixed: dict[int, int]
    edges: dict[tuple[int, int], Vector]

    def label(self, i: int, j: int) -> int:
        return int(self.group.truth[self.group.left[i].key] == self.group.right[j].key)


def queries(groups, aliases, lock=True) -> list[Query]:
    return [Query(g, *design(g, aliases, lock)) for g in groups]


def samples(rows: list[Query]):
    return [(x, q.label(i, j)) for q in rows for (i, j), x in q.edges.items()]


def linear(weights: Vector) -> Scorer:
    return lambda x: sigmoid(math.sumprod(weights, (1.0, *x)))


def mask(x: Vector, drop: str):
    indices = {"semantic": (2, 3, 4), "context": (1, 3, 5), "": ()}[drop]
    return tuple(0.0 if k in indices else v for k, v in enumerate(x))


def matrix(q: Query, scorer: Scorer, cut: int, rank=False, drop=""):
    raw = [[-1] * len(q.group.right) for _ in q.group.left]
    for (i, j), x in q.edges.items():
        value = scorer(mask(x, drop))
        require(math.isfinite(value) and 0 <= value <= 1, "score")
        raw[i][j] = round(10000 * value)
    if rank:
        return [
            [int(v >= 0 and v == max(row) and row.count(v) == 1) for v in row]
            for row in raw
        ]
    return [[v - cut if v >= 0 else -1 for v in row] for row in raw]


def decisions(q: Query, weights: list[list[int]]):
    _, support = solve(weights)
    result = q.fixed.copy()
    for i, choices in enumerate(support):
        if len(choices) == 1 and choices[0] >= 0:
            j = choices[0]
            require(
                i not in result and (i, j) in q.edges and weights[i][j] > 0,
                "invalid_edge",
            )
            result[i] = j
    require(
        len(result) == len(set(result.values()))
        and all(not veto(q.group.left[i], q.group.right[j]) for i, j in result.items()),
        "constraints",
    )
    return result


def assess(rows: list[Query], score: Scorer | None = None, cut=0, rank=False, drop=""):
    n = correct = wrong = truth = present = absent_wrong = 0
    ledger = []
    for q in rows:
        choices = decisions(q, matrix(q, score, cut, rank, drop)) if score else q.fixed
        for i, a in enumerate(q.group.left):
            n += 1
            actual = q.group.truth[a.key]
            truth += actual is not None
            present += any(b.key == actual and not veto(a, b) for b in q.group.right)
            selected = q.group.right[choices[i]].key if i in choices else None
            if selected is not None:
                correct += selected == actual
                wrong += selected != actual
                absent_wrong += actual is None
            ledger.append((a.key, actual, selected, i in q.fixed))
    return {
        **metrics(correct, wrong, truth, n),
        "candidate_recall": present / truth,
        "absent_wrong": absent_wrong,
        "ledger": digest(encode(ledger)),
    }


def points(rows, score):
    return [(round(score(x) * 10000) / 10000, y) for x, y in samples(rows)]


def prepare(trainer=fit_logit, builder=linear, name="linear"):
    blocks = split(panels())
    aliases = dictionary(blocks["lexicon"])
    train = samples(queries(blocks["fit"], aliases))
    weights = trainer(train)
    calibration = queries(blocks["calibration"], aliases)
    selection = queries(blocks["validation"], aliases)
    arms = {}
    keys = {}
    for k, score in {**CONTROLS, name: builder(weights)}.items():
        table = {str(c): assess(selection, score, c) for c in CUTS}
        choices = {
            c: (table[str(c)]["wrong"], -table[str(c)]["correct"], -c) for c in CUTS
        }
        keys[k] = min(choices.values())
        arms[k] = {
            "cut": -keys[k][2],
            "validation": table,
            "calibration": reliability(points(calibration, score)),
        }
    return {
        "version": 1,
        "seed": SEED,
        "pins": PINS,
        "aliases": aliases,
        "weights": weights,
        "name": name,
        "arms": arms,
        "reference": min(CONTROLS, key=lambda k: keys[k]),
        "fit_pairs": len(train),
        "positives": sum(y for _, y in train),
    }


def evaluate(plan: dict, pin: str, builder=linear, prior: dict | None = None):
    require(digest(encode(plan)) == pin, "selection_changed")
    rows = queries(split(panels())["final"], plan["aliases"])
    name = plan["name"]
    require(
        (name == "linear" and prior is None)
        or (name == "neural" and prior is not None),
        "reference",
    )
    base = assess(rows)
    scores = {}
    candidate = builder(plan["weights"])
    for k, score in {**CONTROLS, name: candidate}.items():
        arm = plan["arms"][k]
        cut = arm["cut"]
        pairs = points(rows, score)
        bins = arm["calibration"]["bins"]
        calibrated = [(bins[min(int(p * 5), 4)]["smooth"], y) for p, y in pairs]
        actions = assess(rows, score, cut)
        scores[k] = {
            "actions": actions,
            "shift": assess(rows[8:], score, cut),
            "ordinary": assess(rows[:8], score, cut),
            "additional_correct": actions["correct"] - base["correct"],
            "additional_wrong": actions["wrong"] - base["wrong"],
            "rank": assess(rows, score, rank=True),
            "raw": reliability(pairs),
            "calibrated": reliability(calibrated),
        }
    removed = {
        drop: assess(rows, candidate, plan["arms"][name]["cut"], drop=drop)
        for drop in ("semantic", "context")
    }
    ref = scores[plan["reference"]]
    model = scores[name]
    a = model["actions"]
    others = [scores[k] for k in CONTROLS]
    if prior is not None:
        others.append(prior)
    gates = {
        "safe": a["wrong"] == a["absent_wrong"] == 0,
        "recall": a["candidate_recall"] == 1,
        "gain": a["correct"]
        >= 3 + max([base["correct"]] + [s["actions"]["correct"] for s in others]),
        "attribution": a["correct"] >= 3 + max(s["correct"] for s in removed.values()),
        "ranking": model["rank"]["correct"] > max(s["rank"]["correct"] for s in others),
        "coverage": a["coverage"] >= ref["actions"]["coverage"],
        "calibration": model["calibrated"]["brier"] <= ref["calibrated"]["brier"],
        "shift": model["shift"]["coverage"] >= ref["shift"]["coverage"],
    }
    return {
        "selection": pin,
        "base": base,
        "shift_base": assess(rows[8:]),
        "scores": scores,
        "ablations": removed,
        "gates": gates,
        "decision": "eligible for verification" if all(gates.values()) else "rejected",
    }
