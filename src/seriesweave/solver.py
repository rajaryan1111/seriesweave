"""Exact bounded assignment. Missing, blocked and nonpositive edges mean unmatched."""

from collections.abc import Sequence

from .intake import require

LIMIT = 200
Matrix = Sequence[Sequence[int]]
Solution = tuple[int, tuple[tuple[int, ...], ...]]


def _component(weights: list[list[int]]) -> Solution:
    """Hungarian primal and dual, then support of all tight alternating cycles."""
    n, m = len(weights), len(weights[0])
    size = max(n, m)
    cost = [[0] * (size + 1) for _ in range(size + 1)]
    for i, row in enumerate(weights, 1):
        for j, w in enumerate(row, 1):
            cost[i][j] = -w
    u, v, p, prev = ([0] * (size + 1) for _ in range(4))
    columns = range(1, size + 1)
    for i in columns:
        p[0] = i
        used = [False] * (size + 1)
        best = [10**9] * (size + 1)
        j = 0
        while p[j]:
            used[j] = True
            k = p[j]
            delta = 10**9
            nxt = 0
            for c in columns:
                if used[c]:
                    continue
                distance = cost[k][c] - u[k] - v[c]
                if distance < best[c]:
                    best[c], prev[c] = distance, j
                if best[c] < delta:
                    delta, nxt = best[c], c
            for c in range(size + 1):
                if used[c]:
                    u[p[c]] += delta
                    v[c] -= delta
                else:
                    best[c] -= delta
            j = nxt
        while j:
            p[j] = p[prev[j]]
            j = prev[j]
    chosen = {p[c]: c for c in columns}
    total = -sum(cost[p[c]][c] for c in columns)
    require(total == v[0], "dual_gap")
    tight = [0] * (size + 1)
    for c in columns:
        row = p[c]
        for j in columns:
            reduced = cost[row][j] - u[row] - v[j]
            require(reduced >= 0, "invalid_dual")
            if reduced == 0:
                tight[c] |= 1 << j
    reach = tight.copy()
    for j in columns:
        for c in columns:
            if reach[c] & (1 << j):
                reach[c] |= reach[j]
    support = []
    for i in range(1, n + 1):
        c = chosen[i]
        options = {
            j - 1 if cost[i][j] < 0 else -1
            for j in columns
            if tight[c] & (1 << j) and reach[j] & (1 << c)
        }
        require(bool(options), "support")
        support.append(tuple(sorted(options)))
    return total, tuple(support)


def sparse(n: int, m: int, edges: Sequence[tuple[int, int, int]]) -> Solution:
    require(
        all(type(z) is int and 0 <= z <= LIMIT for z in (n, m)) and len(edges) <= n * m,
        "bounds",
    )
    graph = [set() for _ in range(n + m)]
    gains = {}
    for i, j, w in edges:
        require(
            all(type(z) is int for z in (i, j, w))
            and 0 <= i < n
            and 0 <= j < m
            and 0 < w <= 10000
            and (i, j) not in gains,
            "edge",
        )
        graph[i].add(n + j)
        graph[n + j].add(i)
        gains[i, j] = w
    choices: list[tuple[int, ...]] = [(-1,) for _ in range(n)]
    total = 0
    visited = set()
    for root in range(n):
        if not graph[root] or root in visited:
            continue
        stack = [root]
        part = set()
        while stack:
            node = stack.pop()
            if node in part:
                continue
            part.add(node)
            stack.extend(graph[node] - part)
        visited.update(part)
        left = sorted(i for i in part if i < n)
        right = sorted(j - n for j in part if j >= n)
        val, support = _component([[gains.get((i, j), 0) for j in right] for i in left])
        total += val
        for i, opts in zip(left, support, strict=True):
            choices[i] = tuple(right[j] if j >= 0 else -1 for j in opts)
    return total, tuple(choices)


def solve(matrix: Matrix) -> Solution:
    n = len(matrix)
    m = len(matrix[0]) if n else 0
    require(
        max(n, m) <= LIMIT
        and all(
            len(r) == m and all(type(x) is int and abs(x) <= 10000 for x in r)
            for r in matrix
        ),
        "matrix",
    )
    return sparse(
        n,
        m,
        [(i, j, x) for i, r in enumerate(matrix) for j, x in enumerate(r) if x > 0],
    )


def sensitivity(matrix: Matrix, i: int):
    """Deletion gap in integer utility. Request one row at a time."""
    value, plans = solve(matrix)
    require(type(i) is int and 0 <= i < len(plans), "row")
    if len(plans[i]) != 1 or plans[i][0] < 0:
        return {"target": None, "local_gap": None, "global_gap": 0}
    j = plans[i][0]
    altered = [list(r) for r in matrix]
    altered[i][j] = 0
    return {
        "target": j,
        "local_gap": matrix[i][j] - max(altered[i]),
        "global_gap": value - solve(altered)[0],
    }
