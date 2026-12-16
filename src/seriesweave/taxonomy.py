"""Post-hoc diagnostics only. Never a source of training examples."""

import math
from collections import Counter
from statistics import mean

from . import experiment as f3
from . import learning as old
from .challenge import frozen
from .intake import require
from .match import reconcile


def gradient(data, features, weights, pair):
    grad = [0.0, *weights[1:]]
    for g in data:
        for a in g.left:
            target = g.truth[a.key]
            row = {b.key: features(a, b) for b in g.right}
            for k, x in row.items():
                if pair:
                    if not target or k == target:
                        continue
                    diff = tuple(t - v for t, v in zip(row[target], x, strict=True))
                    samples = [(diff, 1), (tuple(-v for v in diff), 0)]
                else:
                    samples = [(x, int(k == target))]
                for vector, y in samples:
                    z = (1.0, *vector)
                    e = old.sigmoid(math.sumprod(weights, z)) - y
                    for j, v in enumerate(z):
                        grad[j] += v * e
    return max(map(abs, grad))


def distribution(data, features):
    pos = []
    neg = []
    hard = []
    for g in data:
        for a in g.left:
            others = []
            for b in g.right:
                x = features(a, b)
                if g.truth[a.key] == b.key:
                    pos.append(x)
                else:
                    neg.append(x)
                    others.append(x)
            hard.append(max(others, key=lambda v: math.fsum(v)))

    def avg(points):
        return [round(mean(group), 5) for group in zip(*points, strict=True)]

    return {
        "positive": len(pos),
        "negative": len(neg),
        "pos_mean": avg(pos),
        "neg_mean": avg(neg),
        "max_feature_sum_negative_mean": avg(hard),
        "missing_description": sum(not a.description for g in data for a in g.left),
    }


def diagnose():
    e = old.groups()
    model = old.train(e[:12])
    plan = f3.prepare()
    blocks = frozen()
    result = {}
    for name in ("e6", "point", "pair"):
        legacy = name == "e6"
        fit, test = (e[:12], e[16:]) if legacy else (blocks["fit"], blocks["final"])
        features = old.extractor(model.idf) if legacy else f3.features
        weights = model.weights if legacy else plan["weights"][name]
        cutoff = 7000 if legacy else plan["cuts"][name]
        causes = Counter()
        cases = []
        edges = []
        counts = Counter()
        found = total = 0

        def decide(g, c, legacy=legacy, name=name):
            if legacy:
                return old.decide(g, "learned", c, model)
            return reconcile(
                g.left,
                g.right,
                cutoff=c,
                scorer=lambda source, dest: f3.value(
                    source, dest, name, plan["weights"]
                ),
            )

        for g in test:
            src = {a.key: a for a in g.left}
            require(
                {x for x in g.truth.values() if x} == {b.key for b in g.right}
                and len(g.truth) == len(src),
                "truth",
            )
            control = {d.source: d.target for d in reconcile(g.left, g.right)}
            for c in (5000, 7000, 8500, 9500):
                for d in decide(g, c):
                    counts[
                        f"{c}."
                        + (
                            "hold"
                            if d.target is None
                            else "correct"
                            if d.target == g.truth[d.source]
                            else "wrong"
                        )
                    ] += 1
            for d in decide(g, cutoff):
                a = src[d.source]
                wanted = g.truth[d.source]
                scores = dict(d.scores)
                total += int(wanted is not None)
                found += int(wanted in scores)
                edges.extend((p / 10000, int(k == wanted)) for k, p in d.scores)
                high = max(scores.values())
                true = scores.get(wanted) if wanted else None
                visible = lambda x: (
                    x.label,
                    x.identifier,
                    x.description,
                    x.period,
                    x.definition,
                    x.grain,
                    x.unit,
                )
                same = sum(visible(x) == visible(a) for x in g.left)
                if d.target and d.target == wanted:
                    cause = "accepted_correct"
                elif same > 1:
                    cause = "indistinguishable"
                elif not wanted:
                    cause = "absent_error" if d.target else "correct_absence_hold"
                elif control[d.source] == wanted:
                    cause = "deterministic"
                elif not a.description and not a.identifier:
                    cause = "missing_context"
                else:
                    cause = "residual_hypothesis"
                if cause != "accepted_correct":
                    causes[cause] += 1
                cases.append(
                    {
                        "source": a.key,
                        "expected": wanted,
                        "decision": d.target,
                        "cause": cause,
                        "status": d.status,
                        "max_bp": high,
                        "true_bp": true,
                        "rank_best": 1 + sum(v > true for v in scores.values())
                        if true is not None
                        else None,
                        "collision_or_tie": high > cutoff
                        and (d.target is None or scores[d.target] < high),
                        "visible_twins": same - 1,
                    }
                )
        result[name] = {
            "cases": cases,
            "causes": dict(causes),
            "candidate_recall": found / total,
            "max_bp": max(x["max_bp"] for x in cases),
            "gradient": gradient(fit, features, weights, name == "pair"),
            "sensitivity": dict(counts),
            "raw": f3.reliability(edges),
            "fit": distribution(fit, features),
            "test": distribution(test, features),
        }
    return result


if __name__ == "__main__":
    print(old.encode(diagnose()).decode())
