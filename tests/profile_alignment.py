"""Run once on the trusted fixture, including every edge counterfactual."""

import json
import resource
import sys
from pathlib import Path
from statistics import median
from time import perf_counter_ns, process_time


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from seriesweave.alignment import snapshot
    from seriesweave.classify import compare_controls
    from seriesweave.flow import reconcile

    results = {}

    def sample(name, action):
        expected = action()
        samples = []
        for _ in range(30):
            if process_time() > 300:
                raise TimeoutError
            start = perf_counter_ns()
            result = action()
            samples.append((perf_counter_ns() - start) / 1e6)
            if result != expected:
                raise ValueError("unstable")
        results[name] = {
            "p50_ms": median(samples),
            "p95_ms": sorted(samples)[28],
            "samples_ms": samples,
        }

    for size in (4, 10, 20):
        side = {str(i): 2 for i in range(size)}
        values = {
            (str(i), str((i + j) % size)): 1000 - 13 * j + i
            for i in range(size)
            for j in range(4)
        }

        def run(a=side, v=values):
            return reconcile(a, a, v)

        sample(f"flow_{len(values)}", run)
    sample("snapshot", lambda: snapshot([]))
    sample("controls", compare_controls)
    print(
        json.dumps(
            {
                "runs": results,
                "controls": compare_controls(),
                "view": snapshot([])["view"],
                "process_cpu_s": process_time(),
                "maxrss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                / (2**20 if sys.platform == "darwin" else 1024),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
