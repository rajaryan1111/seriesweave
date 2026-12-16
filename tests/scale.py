"""Thirty warmed repetitions. Run in isolation from the repository root."""

import json
import resource
import statistics
import sys
import time
from pathlib import Path


def measure(fn):
    fn()
    samples = []
    for _ in range(30):
        start = time.perf_counter_ns()
        fn()
        samples.append((time.perf_counter_ns() - start) / 1e6)
    return {
        "median": statistics.median(samples),
        "p95": sorted(samples)[28],
        "maximum": max(samples),
        "ms": samples,
    }


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from seriesweave.match import assign
    from seriesweave.solver import solve, sparse

    results = {}
    for n in (6, 10, 50, 100, 200):
        dense = [[900 if i == j else 300 for j in range(n)] for i in range(n)]
        edges = [(i, i, 900) for i in range(n)]
        assert solve(dense) == sparse(n, n, edges)
        if n <= 10:
            assert assign(dense) == solve(dense)
            results[f"mask{n}"] = measure(lambda x=dense: assign(x))
        results[f"dense{n}"] = measure(lambda x=dense: solve(x))
        results[f"sparse{n}"] = measure(lambda n=n, e=edges: sparse(n, n, e))
    print(
        json.dumps(
            {"runs": results, "rss": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        )
    )


if __name__ == "__main__":
    main()
