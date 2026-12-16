"""Run one trusted local job under sampled macOS resource stops."""

import json
import os
import shutil
import signal
import subprocess
import sys
import time


def snapshot():
    raw = subprocess.check_output(
        [
            "/usr/sbin/sysctl",
            "-n",
            "vm.swapusage",
            "kern.memorystatus_vm_pressure_level",
        ],
        text=True,
    )
    swap, pressure = raw.strip().splitlines()
    return {
        "swap_mib": float(swap.split("used =")[1].split("M")[0]),
        "pressure": int(pressure),
        "free_gib": shutil.disk_usage(".").free / 2**30,
    }


def rss(group):
    raw = subprocess.check_output(
        ["/bin/ps", "-axo", "pid=,ppid=,pgid=,rss="], text=True
    )
    rows = [tuple(map(int, line.split())) for line in raw.splitlines() if line.strip()]
    children = {group}
    while True:
        added = {
            pid for pid, ppid, pgid, _ in rows if ppid in children or pgid == group
        } - children
        if not added:
            break
        children.update(added)
    return sum(r for pid, _, _, r in rows if pid in children) / 1024


def main():
    start = snapshot()
    if start["free_gib"] < 15 or start["pressure"] >= 4:
        raise SystemExit("host gate")
    print(json.dumps({"start": start}), file=sys.stderr, flush=True)
    t = time.monotonic()
    peak = growth = red = 0.0
    last = t
    p = subprocess.Popen(sys.argv[1:], start_new_session=True)
    try:
        while True:
            h = snapshot()
            now = time.monotonic()
            red = red + now - last if h["pressure"] >= 4 else 0.0
            last = now
            peak = max(peak, rss(p.pid))
            growth = max(growth, h["swap_mib"] - start["swap_mib"])
            if (
                min(h["free_gib"], start["free_gib"]) < 15
                or growth > 1024
                or red >= 30
                or peak > 3072
                or now - t > 600
            ):
                raise SystemExit("host budget stop")
            if p.poll() is not None:
                break
            time.sleep(0.15)
    finally:
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGTERM)
            p.wait(timeout=5)
        print(
            json.dumps(
                {
                    "end": snapshot(),
                    "sampled_tree_mib": peak,
                    "swap_growth_mib": growth,
                    "elapsed": time.monotonic() - t,
                    "exit": p.returncode,
                }
            ),
            file=sys.stderr,
        )
    return p.returncode


if __name__ == "__main__":
    sys.exit(main())
