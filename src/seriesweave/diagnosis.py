"""Read-only diagnostics over the exposed E6 engineering generator."""

import math
from statistics import mean

from .intake import digest
from .learning import encode, extractor, groups, sigmoid, train, validate


def diagnose():
    data = groups()
    validate(data)
    model = train(data[:12])
    features = extractor(model.idf)
    result = {
        "artifact": digest(model.dump()),
        "features": [
            "header_overlap",
            "header_cosine",
            "header_distance",
            "definition_overlap",
            "definition_cosine",
            "definition_distance",
            "id",
        ],
    }
    for name, part in (
        ("fit", data[:12]),
        ("validation", data[12:16]),
        ("exposed", data[16:]),
    ):
        rows = []
        for group in part:
            pairs = [
                (features(a, b), int(group.truth[a.key] == b.key))
                for a in group.left
                for b in group.right
            ]
            rows.extend(pairs)
        scores = [(sigmoid(math.sumprod(model.weights, (1.0, *x))), y) for x, y in rows]

        def average(label: int, rows=rows):
            return [
                round(mean(x[i] for x, y in rows if y == label), 5) for i in range(7)
            ]

        result[name] = {
            "pairs": len(rows),
            "positives": sum(y for _, y in rows),
            "positive_mean": average(1),
            "negative_mean": average(0),
            "maximum_bp": max(round(p * 10000) for p, _ in scores),
            "brier": mean((p - y) ** 2 for p, y in scores),
            "mean_predicted": mean(p for p, _ in scores),
            "missing_descriptions": sum(
                not a.description for g in part for a in g.left
            ),
            "usable_ids": sum(
                bool(a.identifier) and g.truth[a.key] is not None
                for g in part
                for a in g.left
            ),
        }
        if name == "fit":
            gradient = [0.0, *model.weights[1:]]
            for (x, y), (p, _) in zip(rows, scores, strict=True):
                for i, v in enumerate((1.0, *x)):
                    gradient[i] += (p - y) * v
            result["gradient_infinity"] = max(map(abs, gradient))
    return result


if __name__ == "__main__":
    print(encode(diagnose()).decode())
