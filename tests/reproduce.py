"""Verify prior and advanced engineering evidence without fitting to outcome."""

import json
import sys
from dataclasses import asdict
from pathlib import Path


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from seriesweave.challenge import frozen
    from seriesweave.experiment import evaluate, prepare
    from seriesweave.flagship import demonstrate
    from seriesweave.intake import digest, require
    from seriesweave.learning import encode, groups, run, train
    from seriesweave.lifecycle import PLAN, RESULT, artifact, build

    split = {}
    for k, block in frozen().items():
        records = [asdict(g) for g in block]
        targets = [row.pop("truth") for row in records]
        split[k] = {
            "inputs": digest(encode(records)),
            "targets": digest(encode(targets)),
        }
    old = run()
    historical = digest(encode(old))
    require(
        historical
        == "5533daecb7b7de8e3e4f1b469cf42cc5fc795942945cf826bcfe906b1e15799a",
        "e6",
    )
    require(old["model"] == digest(train(groups()[:12]).dump()), "e6_artifact")
    plan = prepare()
    result = evaluate(plan, PLAN)
    require(
        digest(encode(result)) == RESULT and build(plan, result) == artifact(),
        "artifact",
    )
    print(
        json.dumps(
            {
                "e6": historical,
                "prior_model": old["model"],
                "partitions": split,
                "plan": PLAN,
                "report": RESULT,
                "model": digest(artifact()),
                "flagship": digest(encode(demonstrate())),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
