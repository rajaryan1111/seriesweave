"""Exact within-series changes. Never imported into the worker's evidence catalog."""

import json
import math
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from statistics import median

from .common import Stop, canon, sha

MANIFEST = Path(__file__).with_name("vintages.tsv")

SOURCE = MANIFEST.with_name("observations.json")
DATA_PIN = "4b24f2248d41a66d619ccd2b97fa7d59e2185b4b5fcc3be8d00a226c850fe0e0"
INDEX_PIN = "32c4d84dc64f095d9f1825d65f9e56d0bd6e21fe54bfb162e7f514ab59e2b177"


def percent(a, b):
    return None if a == 0 else str(Fraction((b - a) * 100, a))


def summarize(rows):
    if not rows or len(rows) > 64:
        raise Stop("Insufficient or oversized series")
    first = rows[0]
    diff = []
    results = []
    last = ""
    for r in rows:
        if (
            any(
                r[k] != first[k]
                for k in (
                    "publisher",
                    "id",
                    "unit",
                    "name",
                    "basis",
                    "released",
                    "vintages",
                )
            )
            or len(r["released"]) != 2
            or r["released"][0] >= r["released"][1]
            or r["period"] <= last
        ):
            raise Stop("Incompatible series, period or vintage")
        a, b = r["first"], r["revised"]
        if any(type(n) is not int or abs(n) > 10**12 for n in (a, b)):
            raise Stop("Invalid quantity")
        last = r["period"]
        d = b - a
        diff.append(d)
        results.append(
            {
                "period": last,
                "first": a,
                "revised": b,
                "delta": d,
                "absolute": abs(d),
                "direction": "up" if d > 0 else "down" if d < 0 else "flat",
                "percent": percent(a, b),
                "points": d if first["unit"] == "percent" else None,
                "evidence": sha(r),
            }
        )
    n = len(diff)
    mean = Fraction(sum(diff), n)
    med = median(list(map(Fraction, diff)))
    mad = median([abs(d - med) for d in diff])
    square = Fraction(sum(d * d for d in diff), n)
    var = square - mean * mean
    return {
        "n": n,
        "mean": str(mean),
        "median": str(med),
        "meanAbs": str(Fraction(sum(map(abs, diff)), n)),
        "variance": str(var),
        "sd": round(math.sqrt(var), 6),
        "rms": round(math.sqrt(square), 6),
        "mad": str(mad),
        "flags": [
            r["period"] for r in results if mad and abs(r["delta"] - med) > 3 * mad
        ]
        if mad
        else None,
        "rows": results,
    }


def investigation():
    def checked(path, pin):
        if path.is_symlink() or not path.is_file():
            raise Stop("Published evidence unavailable or changed")
        with path.open("rb") as f:
            payload = f.read(65537)
        if len(payload) > 65536 or sha256(payload).hexdigest() != pin:
            raise Stop("Published evidence unavailable or changed")
        return payload

    raw = json.loads(checked(SOURCE, DATA_PIN))
    index = {}
    for line in checked(MANIFEST, INDEX_PIN).decode("utf-8").splitlines():
        name, url, acquired, checksum = line.split("\t")
        index[name] = {"url": url, "acquired": acquired, "sha256": checksum}
    out = []
    for key in sorted({r["id"] for r in raw}):
        rows = [r for r in raw if r["id"] == key]
        series = {
            k: v for k, v in rows[0].items() if k not in {"first", "revised", "period"}
        }
        out.append(
            {
                **series,
                **summarize(rows),
                "sources": [index[n] for n in series["vintages"]],
            }
        )
    return out


if __name__ == "__main__":
    print(canon(investigation()))
