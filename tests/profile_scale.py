"""Serial synthetic K4 scale probes. Never reads external classification data."""

import json
import resource
import sys
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter_ns, process_time


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from seriesweave.flow import reconcile
    from seriesweave.intake import digest
    from seriesweave.learning import encode
    from seriesweave.scale import decompose, workload

    results = {}

    def sample(key, fn):
        first = fn()
        times = []
        for _ in range(30):
            if process_time() > 300:
                raise TimeoutError
            start = perf_counter_ns()
            out = fn()
            times.append((perf_counter_ns() - start) / 1e6)
            if first != out:
                raise ValueError("unstable")
        results[key] = {"p50": median(times), "p95": sorted(times)[28], "ms": times}
        return first

    small = workload(20, 20)
    ref = sample("reference80", lambda: reconcile(*small))

    def probe(label, a, b, w):
        result = sample(label, lambda: decompose(a, b, w))
        fit = result.fit
        checks = [
            (edge, fit.loss[edge], edge in fit.chosen) for edge in sorted(fit.loss)
        ]
        results[label].update(
            {
                "old": len(a),
                "new": len(b),
                "edges": len(w),
                "components": result.components,
                "held": len(result.held),
                "solved_edges": len(checks),
                "ties": list(fit.loss.values()).count(0),
                "chosen": len(fit.chosen),
                "isolated": len(result.isolated_left) + len(result.isolated_right),
                "sha256": digest(encode([checks, sorted(result.held)])),
            }
        )
        return result

    if probe("fast80", *small).fit != ref:
        raise ValueError("parity")
    probe("medium", *workload(200, 210))
    a, b, w = workload(615, 651)
    probe("sparse", a, b, w)
    rng = Random(809)
    mixed = {e: rng.choice([-1, 0, 0, 500, 500, 1000]) for e in w}
    probe(
        "mixed", {k: 1 + int(k) % 2 for k in a}, {k: 1 + int(k) % 3 for k in b}, mixed
    )
    for i in range(20, 615, 20):
        w[str(i - 1), str(i)] = 1
    probe("joined", a, b, w)
    print(
        json.dumps(
            {
                "runs": results,
                "cpu_s": process_time(),
                "peak_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                / (2**20 if sys.platform == "darwin" else 1024),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
