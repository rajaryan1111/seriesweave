"""Bounded exact bipartite b-matching with optional unmatched capacity."""

from collections import Counter
from dataclasses import dataclass

from .intake import require

Edge = tuple[str, str]
Node = tuple[int, str]


@dataclass(frozen=True)
class Alignment:
    value: int
    chosen: frozenset[Edge]
    loss: dict[Edge, int | None]


def _best(
    left: dict[str, int],
    right: dict[str, int],
    values: dict[Edge, int],
    locked: frozenset[Edge],
    omit: Edge | None = None,
) -> tuple[int, frozenset[Edge]] | None:
    chosen = set(locked)
    a = Counter(x for x, _ in chosen)
    b = Counter(y for _, y in chosen)
    if any(a[x] > left[x] for x in a) or any(b[y] > right[y] for y in b):
        return None
    # Source and sink arcs are implicit. Reverse arcs let later units reroute
    # earlier units, except where a reviewer has pinned the edge.
    edges = sorted(values.keys() - locked - {omit})
    while True:
        dist: dict[Node, int] = {(0, x): 0 for x in left if a[x] < left[x]}
        prev: dict[Node, tuple[Node, Edge]] = {}
        for _ in range(len(left) + len(right) - 1):
            changed = False
            for e in edges:
                x, y = e
                u, v, c = (0, x), (1, y), -values[e]
                if e in chosen:
                    u, v, c = v, u, -c
                if u in dist and (v not in dist or dist[u] + c < dist[v]):
                    dist[v] = dist[u] + c
                    prev[v] = (u, e)
                    changed = True
            if not changed:
                break
        cost, end = min(
            ((d, y) for (k, y), d in dist.items() if k and b[y] < right[y]),
            default=(0, ""),
        )
        if cost >= 0:
            return sum(values[e] for e in chosen), frozenset(chosen)
        b[end] += 1
        node = (1, end)
        while node in prev:
            node, e = prev[node]
            chosen.symmetric_difference_update((e,))
        a[node[1]] += 1


def validate_graph(
    left: dict[str, int],
    right: dict[str, int],
    values: dict[Edge, int],
    locked: frozenset[Edge],
    *,
    vertices: int,
    edges: int,
) -> None:
    for side in (left, right):
        require(
            len(side) <= vertices
            and all(
                type(x) is str and 0 < len(x) <= 32 and type(n) is int and 1 <= n <= 8
                for x, n in side.items()
            ),
            "capacity",
        )
    require(
        len(values) <= edges and len(locked) <= len(values) and locked <= values.keys(),
        "edges",
    )
    for edge, score in values.items():
        require(
            type(edge) is tuple
            and len(edge) == 2
            and edge[0] in left
            and edge[1] in right
            and type(score) is int
            and abs(score) <= 10000,
            "edge",
        )


def reconcile(
    left: dict[str, int],
    right: dict[str, int],
    values: dict[Edge, int],
    locked: frozenset[Edge] = frozenset(),
) -> Alignment:
    """Input consists only of admissible edges. None denotes an infeasible opposite state."""
    validate_graph(left, right, values, locked, vertices=24, edges=80)
    best = _best(left, right, values, locked)
    if best is None:
        from .intake import Fault

        raise Fault("infeasible")
    value, chosen = best
    loss: dict[Edge, int | None] = {}
    for e in sorted(values):
        other = None
        if e not in locked:
            other = (
                _best(left, right, values, locked, e)
                if e in chosen
                else _best(left, right, values, locked | {e})
            )
        loss[e] = None if other is None else value - other[0]
    return Alignment(value, chosen, loss)
