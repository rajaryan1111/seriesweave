"""Recompute and cross-check synthetic shadow assignments, never install scores."""

import sys

from .intake import digest, require
from .learning import encode
from .match import assign
from .neural import network, train
from .qualification import assess, decisions, evaluate, linear, matrix, prepare, queries
from .residual import panels, split
from .solver import sensitivity, solve

PINS = {
    "linear": (
        "714435c59d13fc1c4963c2f54248389404529f8b2b87b6b9af469cfd13b9ef1f",
        "0c2fd792f56935284d644435fbb497f90cca431dce089e559493f75065bd0702",
    ),
    "neural": (
        "a8386c27db3b1087961583a331c72f3ddee0c26cc953e9487cec11aa21dd53de",
        "1c59c87f23e75a03519022412b02e0c07a4a59d2e25b04ca053b21b01f293d81",
    ),
}


def probe(plan, score, locked):
    groups = split(panels())["final"]
    rows = queries(groups, plan["aliases"], locked)
    baseline = queries(groups, plan["aliases"])
    cut = plan["arms"][plan["name"]]["cut"]
    gaps = []
    tied = lost = 0
    for q, ref in zip(rows, baseline, strict=True):
        mat = matrix(q, score, cut)
        optimum, support = assign(mat)
        require((optimum, support) == solve(mat), "oracle")
        tied += sum(len(o) > 1 for o in support)
        result = decisions(q, mat)
        lost += sum(result.get(i) != j for i, j in ref.fixed.items())
        for i, j in result.items():
            if i in q.fixed:
                continue
            change = sensitivity(mat, i)
            altered = [r.copy() for r in mat]
            altered[i][j] = 0
            gap = optimum - assign(altered)[0]
            require(
                change["target"] == j and gap == change["global_gap"] and gap > 0,
                "sensitivity",
            )
            gaps.append(gap)
    require(not locked or lost == 0, "override")
    return {
        "actions": assess(rows, score, cut),
        "comparison_count": len(rows),
        "ties": tied,
        "lost": lost,
        "deletions": len(gaps),
        "minimum_gap": min(gaps, default=None),
        "within_100bp": sum(d <= 100 for d in gaps),
    }


def replay():
    experiments = {}
    prior = None
    for arm, builder in (("linear", linear), ("neural", network)):
        plan = prepare() if arm == "linear" else prepare(train, network, "neural")
        pin, expected = PINS[arm]
        result = evaluate(plan, pin, builder, prior)
        require(digest(encode(result)) == expected, "result_changed")
        prior = result["scores"][arm]
        score = builder(plan["weights"])
        hybrid = probe(plan, score, True)
        require(hybrid["actions"] == prior["actions"], "replay")
        experiments[arm] = {
            "plan": plan,
            "result": result,
            "hybrid": hybrid,
            "alone": probe(plan, score, False),
        }
    return {"version": 1, "experiments": experiments}


def dashboard(report):
    runs = report["experiments"]
    first = runs["linear"]["result"]
    summary = {}
    for name in ("lookup", "linear", "neural"):
        result = runs[name if name != "lookup" else "linear"]["result"]
        score = result["scores"][name]
        summary[name] = {
            "actions": score["actions"],
            "rank": score["rank"]["correct"],
            "shift": score["shift"]["correct"],
            "calibrated": score["calibrated"],
            "status": result["decision"] if name != "lookup" else "control",
            "failed": sorted(key for key, v in result["gates"].items() if not v)
            if name != "lookup"
            else [],
        }
    return {
        "version": 1,
        "base": first["base"],
        "summary": summary,
        "report": digest(encode(report)),
    }


if __name__ == "__main__":
    report = replay()
    sys.stdout.buffer.write(
        encode(dashboard(report) if sys.argv[1:] == ["summary"] else report)
    )
