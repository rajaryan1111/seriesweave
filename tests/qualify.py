"""Bounded M3 measurements, including first and warmed calls. No user input."""

import json
import platform
import resource
import sqlite3
import subprocess
import sys
import tempfile
import time
from contextlib import closing
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]


def sample():
    from seriesweave.challenge import frozen
    from seriesweave.desk import Desk, review
    from seriesweave.experiment import fit, tables
    from seriesweave.ledger import connect
    from seriesweave.neural import network, train
    from seriesweave.qualification import assess, fit_logit, linear, queries, samples
    from seriesweave.residual import dictionary, panels, split
    from seriesweave.series import read
    from seriesweave.solver import solve

    wall = {}
    cpu = {}

    def measure(k, fn):
        w = time.perf_counter_ns()
        c = time.process_time_ns()
        out = fn()
        cpu[k] = (time.process_time_ns() - c) / 1e6
        wall[k] = (time.perf_counter_ns() - w) / 1e6
        return out

    for key in ("transit", "grid"):
        assert len(measure("read_" + key, lambda key=key: read(key, 2)).rows) == 24
        assert (
            len(measure("review_" + key, lambda key=key: review(key, 2))["effects"])
            == 42
        )
    for n in (10, 50, 200):
        matrix = [[500 if j == i else 100 for j in range(n)] for i in range(n)]
        assert measure("solve_" + str(n), lambda m=matrix: solve(m))[0] == 500 * n
    with (
        tempfile.TemporaryDirectory() as folder,
        closing(connect(Path(folder).resolve())) as db,
    ):
        desk = Desk(db)
        for i, name in enumerate(("Elm", "Bank", "Cove", "Ridge", "edition")):
            request = {
                "source": "transit",
                "edition": 2,
                "op": name,
                "scope": name,
                "revision": i,
                "choice": "approve",
            }
            assert (
                measure("commit_" + str(i + 1), lambda r=request: desk.record(r))
                == i + 1
            )
        assert len(measure("log_5", desk.log)) == 5
        assert measure("restore_5", desk.rehearse)["count"] == 5
        size = (Path(folder) / "live.db").stat().st_size
    blocks = split(panels())
    aliases = dictionary(blocks["lexicon"])
    pairs = samples(queries(blocks["fit"], aliases))
    residual = queries(blocks["final"], aliases)
    for k, trainer, build, cut in (
        ("linear", fit_logit, linear, 7000),
        ("neural", train, network, 9500),
    ):
        weights = measure("train_" + k, lambda train_fn=trainer: train_fn(pairs))
        score = build(weights)
        for n in (1, 8, 16):
            actions = measure(
                k + "_" + str(n * 6),
                lambda x=residual[:n], f=score, c=cut: assess(x, f, c),
            )
            assert actions["n"] == 6 * n and actions["wrong"] == 0
    g = frozen()
    weights = measure("fit_both", lambda: fit(g["fit"]))
    assert (
        len(measure("score_30", lambda: tables(g["select"][:1], "point", weights))) == 1
    )
    return {
        "wall_ms": wall,
        "cpu_ms": cpu,
        "rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "db_bytes": size,
    }


def summary(rows):
    def stats(values):
        return {"p50": median(values), "p95": sorted(values)[28], "max": max(values)}

    return {k: stats([r["wall_ms"][k] for r in rows]) for k in rows[0]["wall_ms"]}


def main():
    sys.path.insert(0, str(ROOT / "src"))
    if sys.platform != "darwin" or not __debug__:
        raise SystemExit("Use unoptimized native macOS Python")
    if sys.argv[1:] == ["one"]:
        print(json.dumps(sample()))
        return
    fresh = [
        json.loads(
            subprocess.check_output(
                [
                    sys.executable,
                    "-I",
                    "-B",
                    "-S",
                    str(Path(__file__).resolve()),
                    "one",
                ],
                timeout=15,
            )
        )
        for _ in range(30)
    ]
    sample()
    warm = [sample() for _ in range(30)]
    print(
        json.dumps(
            {
                "os": platform.mac_ver()[0],
                "cpu": platform.machine(),
                "python": platform.python_version(),
                "sqlite": sqlite3.sqlite_version,
                "fresh": fresh,
                "warm": warm,
                "summary": {"fresh": summary(fresh), "warm": summary(warm)},
            }
        )
    )


if __name__ == "__main__":
    main()
