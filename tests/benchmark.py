"""Darwin engineering measurements. No user files or network. Run from a trusted checkout."""

import json
import math
import platform
import resource
import shutil
import sqlite3
import statistics
import subprocess
import sys
import tempfile
import time
from contextlib import ExitStack, closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 30


def batch():
    from seriesweave.history import Graph, Timeline, impact
    from seriesweave.intake import CATALOG, Fault, decode, digest, fixture, require
    from seriesweave.learning import decide, groups, train
    from seriesweave.ledger import Authority, Ledger, connect
    from seriesweave.match import assign
    from seriesweave.product import scenario

    wall = {}
    cpu = {}
    inputs = {}

    def timed(name, fn):
        t = time.perf_counter_ns()
        c = time.process_time_ns()
        result = fn()
        cpu[name] = (time.process_time_ns() - c) / 1e6
        wall[name] = (time.perf_counter_ns() - t) / 1e6
        return result

    a, b = fixture("A"), fixture("B")
    head, row, _ = CATALOG["A"].splitlines()
    for n in (10, 1000, 10000):
        raw = (
            head
            + b"\n"
            + b"".join(row.replace(b"East", f"R{i}".encode()) + b"\n" for i in range(n))
        )
        inputs[str(n)] = digest(raw)
        require(
            len(timed(f"decode_{n}", lambda raw=raw: decode(raw)).facts) == n, "shape"
        )

    def denied():
        try:
            decode(raw + b"extra\n")
        except Fault as exc:
            return str(exc)
        return ""

    require(timed("deny_10001", denied) == "file_limit", "limit")
    for n in (2, 6, 10):
        matrix = [[9 if i == j else 7 for j in range(n)] for i in range(n)]
        require(timed(f"assign_{n}", lambda m=matrix: assign(m))[0] == 9 * n, "optimum")
    h = Timeline().append(a, 1)
    for i in range(2, 1001):
        h = h.notice(i)
        if i in (2, 100, 1000):
            require(timed(f"asof_{i}", lambda i=i, h=h: h.asof(i)) == a, "history")
    for n in (2, 100, 1000):
        g = Graph({f"R{i}": (f"R{i - 1}" if i else "East",) for i in range(n)})
        require(
            len(timed(f"impact_{n}", lambda g=g: impact(a, b, g))) == n, "traversal"
        )
    with tempfile.TemporaryDirectory() as tmp, ExitStack() as ctx:
        root = Path(tmp).resolve()
        auth = Authority()
        live, saved, dest = [
            Ledger(ctx.enter_context(closing(connect(root, name))), auth)
            for name in ("live", "backup", "restore")
        ]
        live.receive(a, 1)
        p = live.preview("A", "op", "nonce", 20)
        require(timed("commit_1", lambda: live.commit(p, 2)) == 1, "commit")
        point = live.backup(saved)
        timed("restore_1", lambda: saved.restore(dest, point))
        require(dest.read(1) == a, "restore")
        db = (root / "live.db").stat().st_size
        storage = sum(p.stat().st_size for p in root.iterdir())
    data = groups()
    m = timed("train_360", lambda: train(data[:12]))
    require(
        len(timed("infer_30", lambda: decide(data[16], "learned", 7000, m))) == 6,
        "infer",
    )
    report = timed("walkthrough", lambda: scenario("walkthrough"))
    inputs["walkthrough"] = digest(json.dumps(report, sort_keys=True).encode())
    inputs["model"] = digest(m.dump())
    return {
        "wall_ms": wall,
        "cpu_ms": cpu,
        "inputs": inputs,
        "live_bytes": db,
        "scratch_snapshot_bytes": storage,
        "self_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "child_rss_bytes": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
    }


def summarize(samples):
    result = {}
    for name in samples[0]["wall_ms"]:
        values = sorted(s["wall_ms"][name] for s in samples)
        result[name] = [
            statistics.median(values),
            values[math.ceil(len(values) * 0.95) - 1],
            max(values),
        ]
    return result


def host():
    def read(*args):
        return (
            subprocess.check_output(args, text=True, timeout=5).strip().splitlines()[-1]
        )

    return {
        "free_bytes": shutil.disk_usage(".").free,
        "pressure": read("/usr/bin/memory_pressure", "-Q"),
        "swap": read("/usr/sbin/sysctl", "-n", "vm.swapusage"),
        "cpu": read("/usr/sbin/sysctl", "-n", "machdep.cpu.brand_string"),
        "ram": read("/usr/sbin/sysctl", "-n", "hw.memsize"),
        "os": platform.mac_ver()[0],
        "machine": platform.machine(),
        "python": platform.python_version(),
        "sqlite": sqlite3.sqlite_version,
    }


def main():
    if sys.platform != "darwin":
        raise SystemExit("Qualification runner requires macOS")
    sys.path.insert(0, str(ROOT / "src"))
    if sys.argv[1:] == ["child"]:
        print(json.dumps(batch()))
        return
    if len(sys.argv) != 1:
        raise SystemExit("no options")
    start = host()

    def check():
        h = host()
        if (
            h["free_bytes"] < 15 * 1024**3
            or float(h["swap"].split("used =")[1].split("M")[0])
            - float(start["swap"].split("used =")[1].split("M")[0])
            > 1024
        ):
            raise SystemExit("host budget")
        return h

    check()
    fresh = []
    for _ in range(N):
        fresh.append(
            json.loads(
                subprocess.check_output(
                    [
                        sys.executable,
                        "-I",
                        "-B",
                        "-S",
                        str(Path(__file__).resolve()),
                        "child",
                    ],
                    timeout=30,
                )
            )
        )
        check()
    batch()
    warm = []
    for _ in range(N):
        warm.append(batch())
        check()
    if any(
        s["inputs"] != fresh[0]["inputs"]
        or s["self_rss_bytes"] + s["child_rss_bytes"] > 3 * 1024**3
        for s in fresh + warm
    ):
        raise SystemExit("drift or budget")
    print(
        json.dumps(
            {
                "host": start,
                "end": check(),
                "fresh": fresh,
                "warm": warm,
                "summary": {"fresh": summarize(fresh), "warm": summarize(warm)},
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
