"""Fictional Lumen craft register. No file intake and no learning path."""

import re
from collections import Counter
from dataclasses import dataclass
from math import log, sqrt

from .flow import Edge, reconcile
from .intake import require


@dataclass(frozen=True)
class Node:
    code: str
    title: str
    parent: str
    capacity: int = 1
    note: str = ""


def fixture():
    roots = (Node("G", "Glass", ""), Node("S", "Services", ""))
    return (
        roots
        + (
            Node("01", "Lamp glass", "G", 2),
            Node("02", "Lantern repair", "S"),
            Node("03", "Lamp repair", "S"),
            Node("04", "Glass beads", "G"),
            Node("05", "Glass polishing", "S", note="Hand tools"),
            Node("06", "Lamp hire", "S"),
        ),
        roots
        + (
            Node("10", "Lamp glass clear", "G"),
            Node("11", "Lamp glass opal", "G"),
            Node("30", "Lantern lamp repair", "S", 2),
            Node("04", "Glass beads", "G"),
            Node("50", "Glass polishing", "S", note="Hand tools"),
            Node("51", "Glass polishing", "S", note="Machine tools"),
            Node("06", "Kiln inspection", "S"),
        ),
    )


def tokens(title: str):
    return re.findall(r"[a-z0-9]+", title.lower())


def inventory(nodes: tuple[Node, ...]):
    require(0 < len(nodes) <= 24, "size")
    items: dict[str, Node] = {}
    for n in nodes:
        require(
            type(n) is Node
            and all(type(v) is str for v in (n.code, n.title, n.parent, n.note))
            and bool(re.fullmatch("[A-Za-z0-9]{1,8}", n.code))
            and n.code not in items
            and len(n.title) <= 96
            and bool(tokens(n.title))
            and len(n.note) <= 96
            and type(n.capacity) is int
            and 1 <= n.capacity <= 8,
            "category",
        )
        items[n.code] = n
    for n in nodes:
        seen = {n.code}
        while n.parent:
            require(n.parent in items and n.parent not in seen, "hierarchy")
            seen.add(n.parent)
            n = items[n.parent]
    return {k: items[k] for k in sorted(items.keys() - {n.parent for n in nodes})}


def edit(a: str, b: str):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row = row, [i]
        for j, y in enumerate(b, 1):
            row.append(min(row[-1] + 1, prev[j] + 1, prev[j - 1] + (x != y)))
    return 1 - row[-1] / max(len(a), len(b))


def scores(old: tuple[Node, ...], new: tuple[Node, ...]):
    left, right = inventory(old), inventory(new)
    # Only these two editorial parent pairs are authorized in this fixture.
    allowed = [
        (x, y)
        for x in left.values()
        for y in right.values()
        if (x.parent, y.parent) in {("G", "G"), ("S", "S")}
    ]
    require(len(allowed) <= 80, "edges")
    df = Counter(t for n in right.values() for t in set(tokens(n.title)))

    def vector(words: list[str]):
        return {
            t: f * (1 + log((len(right) + 1) / (df[t] + 1)))
            for t, f in Counter(words).items()
        }

    def norm(v: dict[str, float]):
        return sqrt(sum(x * x for x in v.values()))

    out: dict[Edge, dict[str, int]] = {}
    for x, y in allowed:
        a, b = tokens(x.title), tokens(y.title)
        u, v = vector(a), vector(b)
        cosine = sum(f * v.get(t, 0) for t, f in u.items()) / (norm(u) * norm(v))
        overlap = len(set(a) & set(b)) / len(set(a) | set(b))
        distance = edit(" ".join(a), " ".join(b))
        raw = {
            "code": float(x.code == y.code),
            "title": float(a == b),
            "token": overlap,
            "edit": distance,
            "tfidf": cosine,
            "parent": 1.0,
            "blend": 0.45 * overlap + 0.35 * cosine + 0.2 * distance,
        }
        out[x.code, y.code] = {k: round(10000 * s) for k, s in raw.items()}
    return out


CUT = 4500


def compare_controls():
    old, new = fixture()
    features = scores(old, new)
    # Test oracle only. Neither ranking nor review reads it.
    expected = {
        ("01", "10"),
        ("01", "11"),
        ("02", "30"),
        ("03", "30"),
        ("04", "04"),
        ("05", "50"),
    }
    result = {}
    for key in next(iter(features.values())):
        fit = reconcile(
            {n.code: n.capacity for n in inventory(old).values()},
            {n.code: n.capacity for n in inventory(new).values()},
            {e: v[key] - CUT for e, v in features.items()},
        )
        stable = {e for e in fit.chosen if fit.loss[e]}
        result[key] = {
            "hits": len(stable & expected),
            "miss": len(stable - expected),
            "uncovered": len(expected - stable),
            "ties": list(fit.loss.values()).count(0),
        }
    return result
