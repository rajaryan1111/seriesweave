"""Exact sensitivity on disconnected sparse graphs with explicit component holds."""

from collections import Counter, defaultdict
from dataclasses import dataclass

from .flow import Alignment, Edge, Node, _best, validate_graph
from .intake import Fault, require


@dataclass(frozen=True)
class Result:
    # The objective is local to solved components when held is nonempty.
    fit: Alignment
    held: frozenset[Edge]
    isolated_left: tuple[str, ...]
    isolated_right: tuple[str, ...]
    components: int
    held_components: int

    @property
    def complete(self) -> bool:
        return not self.held


def _component(
    a: dict[str, int], b: dict[str, int], w: dict[Edge, int], locks: frozenset[Edge]
) -> Alignment:
    best = _best(a, b, w, locks)
    if best is None:
        raise Fault("infeasible")
    value, chosen = best
    # Optional throughput permits one common source/sink (node 0).
    l = {x: i for i, x in enumerate(sorted(a), 1)}
    r = {x: i for i, x in enumerate(sorted(b), 1 + len(a))}
    n = len(a) + len(b) + 1
    inf = 10**9
    dist = [[inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for k, (side, index) in enumerate(((a, l), (b, r))):
        used = Counter(e[k] for e in chosen)
        pinned = Counter(e[k] for e in locks)
        for key, i in index.items():
            u, v = (0, i) if k == 0 else (i, 0)
            if used[key] < side[key]:
                dist[u][v] = 0
            if used[key] > pinned[key]:
                dist[v][u] = 0
    arcs = {}
    for e, weight in w.items():
        if e in locks:
            continue
        u, v, c = l[e[0]], r[e[1]], -weight
        if e in chosen:
            u, v, c = v, u, -c
        dist[u][v] = c
        arcs[e] = (u, v, c)
    # A forced flip must complete a residual cycle. Negative cycles would
    # contradict optimality, so a cheapest simple return path suffices.
    for k, via in enumerate(dist):
        for row in dist:
            cost = row[k]
            if cost == inf:
                continue
            for j, tail in enumerate(via):
                if tail != inf and cost + tail < row[j]:
                    row[j] = cost + tail
    require(all(dist[i][i] == 0 for i in range(n)), "negative_cycle")
    loss: dict[Edge, int | None] = dict.fromkeys(w)
    for e, (u, v, c) in arcs.items():
        if dist[v][u] != inf:
            loss[e] = c + dist[v][u]
    return Alignment(value, chosen, loss)


def decompose(
    left: dict[str, int],
    right: dict[str, int],
    values: dict[Edge, int],
    locked: frozenset[Edge] = frozenset(),
) -> Result:
    """Only post-mask edges. A component is never truncated or partially solved."""
    validate_graph(left, right, values, locked, vertices=2000, edges=10000)
    for k, side in enumerate((left, right)):
        used = Counter(e[k] for e in locked)
        require(all(n <= side[x] for x, n in used.items()), "infeasible")
    adj: dict[Node, list[Node]] = defaultdict(list)
    for x, y in sorted(values):
        adj[0, x].append((1, y))
        adj[1, y].append((0, x))
    seen: set[Node] = set()
    held: set[Edge] = set()
    selected: set[Edge] = set()
    loss: dict[Edge, int | None] = {}
    total = components = over = 0
    for start in sorted(adj):
        if start in seen:
            continue
        components += 1
        stack = [start]
        a: dict[str, int] = {}
        b: dict[str, int] = {}
        w: dict[Edge, int] = {}
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            k, x = v
            if k == 0:
                a[x] = left[x]
                for _, y in adj[v]:
                    w[x, y] = values[x, y]
            else:
                b[x] = right[x]
            stack.extend(adj[v])
        if len(a) > 24 or len(b) > 24 or len(w) > 80:
            held.update(w)
            over += 1
            continue
        fit = _component(a, b, w, locked.intersection(w))
        total += fit.value
        selected.update(fit.chosen)
        loss.update(fit.loss)
    return Result(
        Alignment(total, frozenset(selected), loss),
        frozenset(held),
        tuple(sorted(x for x in left if (0, x) not in adj)),
        tuple(sorted(x for x in right if (1, x) not in adj)),
        components,
        over,
    )


def workload(old: int, new: int):
    """Fictional permitted sibling blocks. Names carry no correspondence evidence."""
    require(type(old) is int and type(new) is int and 1 <= old <= new <= 2000, "size")
    left = {str(i): 1 for i in range(old)}
    right = {str(i): 1 for i in range(new)}
    edges: dict[Edge, int] = {}
    for base in range(0, old, 20):
        size = min(20, old - base)
        for i in range(size):
            for j in range(min(4, size)):
                edges[str(base + i), str(base + (i + j) % size)] = 1000 - 10 * j
    return left, right, edges
