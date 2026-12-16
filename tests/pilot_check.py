"""Verify an already authorized private receipt directory. Never acquire inputs."""

import json
import os
import resource
import sys
import time
from pathlib import Path
from statistics import median


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from seriesweave.annotation import annotations
    from seriesweave.controls import axes, controls, eligibility, verify_optimizer
    from seriesweave.intake import digest, require
    from seriesweave.learning import encode
    from seriesweave.pilot import isolated

    require(sys.argv[1:] in ([], ["--measure"]), "mode")
    root = Path(os.environ["SERIESWEAVE_PILOT"])
    samples = []
    repeat = 30 if sys.argv[1:] else 1
    pin = None
    for _ in range(repeat):
        start = time.perf_counter_ns()
        raw = isolated(root)
        a = time.perf_counter_ns()
        labels = annotations(raw)
        scores = controls(raw)
        decision = eligibility(scores)
        b = time.perf_counter_ns()
        math = verify_optimizer(*axes(raw))
        end = time.perf_counter_ns()
        require(
            labels["unique"] == 22
            and labels["unmatched"] == 0
            and scores["eligible"] == 22
            and scores["candidate_pairs"] == 484
            and not decision["fit_allowed"],
            "pilot",
        )
        require(
            all(
                r["correct"] == 22 and r["wrong"] == 0 and r["candidate_recall"] == 1
                for r in scores["controls"].values()
            ),
            "controls",
        )
        require(
            all(
                r["held"] == r["ambiguous"] == 22
                for r in scores["without_period"].values()
            ),
            "ablation",
        )
        hashes = {
            "report": digest(raw),
            "annotations": digest(encode(labels)),
            "controls": digest(encode(scores)),
            "decision": digest(encode({"qualification": decision, "optimizer": math})),
        }
        if pin is None:
            pin = hashes
        require(pin == hashes, "repeat")
        samples.append(
            {
                "restricted_worker_ms": (a - start) / 1e6,
                "controls_ms": (b - a) / 1e6,
                "optimizer_audit_ms": (end - b) / 1e6,
                "total_ms": (end - start) / 1e6,
            }
        )
    stats = {}
    if repeat == 30:
        for name in samples[0]:
            values = sorted(row[name] for row in samples)
            stats[name] = {
                "median": median(values),
                "p95": values[28],
                "maximum": max(values),
            }
    print(
        json.dumps(
            {
                "digests": pin,
                "timing": stats,
                "samples": samples,
                "parent_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "child_rss_bytes": resource.getrusage(
                    resource.RUSAGE_CHILDREN
                ).ru_maxrss,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
