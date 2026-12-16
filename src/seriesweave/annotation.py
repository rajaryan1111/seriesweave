"""Coordinate continuity diagnostics, never independent semantic labels."""

import json
from dataclasses import dataclass

from .admission import DATASET
from .intake import digest, require
from .pilot import OUTPUT_SHA, SPECS


@dataclass(frozen=True)
class Coordinate:
    dataset: str
    frequency: str
    geo: str
    unit: str
    adjustment: str
    quarter: str


def axes(report: bytes):
    # Each input had to prove its own full category index before normalization.
    require(digest(report) == OUTPUT_SHA, "report")
    doc = json.loads(report)

    def series(i):
        spec = SPECS[i]
        require(doc["hashes"][i] == spec.sha and not doc["label_changes"], "continuity")
        return tuple(
            Coordinate(DATASET, "Q", spec.geography, spec.unit, spec.adjustment, t)
            for t in spec.quarters
        )

    return series(0), tuple(reversed(series(1)))


def annotate(old: tuple[Coordinate, ...], new: tuple[Coordinate, ...]):
    require(
        0 < len(old) <= 22
        and 0 < len(new) <= 22
        and len(set(old)) == len(old)
        and len(set(new)) == len(new),
        "duplicate_or_limit",
    )
    targets = {row: i for i, row in enumerate(new)}
    labels = []
    for i, x in enumerate(old):
        j = targets.get(x)
        labels.append(
            {
                "quarter": x.quarter,
                "left": i,
                "right": j,
                "reason": "full coordinate shared"
                if j is not None
                else "no exact counterpart",
                "confidence": "coordinate only" if j is not None else "unresolved",
                "independent": False,
            }
        )
    agreed = sum(x in targets for x in old)
    return {
        "unique": agreed,
        "unmatched": len(old) - agreed,
        "new_only": len(set(new) - set(old)),
        "enrolled": len(old),
        "labels": labels,
    }


def annotations(report: bytes):
    a, b = axes(report)
    doc = json.loads(report)
    result = annotate(a, b)
    for item, row in zip(result["labels"], doc["rows"], strict=True):
        require(item["quarter"] == row["quarter"], "order")
        item.update(
            {
                "source_hashes": doc["hashes"],
                "pointers": row["pointers"],
                "status": row["status"],
                "label_source": "Eurostat published axes",
                "semantic_truth": None,
            }
        )
    return result
