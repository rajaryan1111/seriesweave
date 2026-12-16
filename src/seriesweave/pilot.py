"""Read exactly the two pre-admitted private receipts in a restricted child."""

import os
import resource
import stat
import subprocess
import sys
from decimal import localcontext
from pathlib import Path

from .admission import CATALOGUE, DATASET
from .intake import Fault, digest, require
from .learning import encode
from .vintage import Spec, Vintage, parse

PINS = (
    "d80d8e3a0d49a92a9067cafcf92f2a17dcc63450dfdb7e2e59484bb27c0c2323",
    "595a78babec8b6f49735c31c36cb2dee4ab7a42522938fae580f06f480e02152",
)
PERIODS = tuple(f"{2021 + i // 4}-Q{i % 4 + 1}" for i in range(22))
OUTPUT_SHA = "eb6af60269b9bca61b574bedde47df4f1a94e8b2808b346c217972aca5ca9dbf"
POLICY = "(version 1)(allow default)(deny network*)(deny file-write*)"
SPECS = tuple(
    Spec("ESTAT", "EU", str(v), "SCA", "CLV05_MEUR", PERIODS, pin)
    for v, pin in zip(CATALOGUE.releases, PINS, strict=True)
)
ACCESS = ("2026-12-16T12:29:35.907407Z", "2026-12-16T12:29:37.218025Z")


def private_bytes(path: Path) -> bytes:
    require(path.is_absolute() and path.resolve() == path, "path")
    parent = path.parent.stat()
    require(parent.st_uid == os.getuid() and not parent.st_mode & 0o277, "directory")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        f = os.fstat(fd)
        require(
            stat.S_ISREG(f.st_mode)
            and f.st_uid == os.getuid()
            and f.st_nlink == 1
            and not f.st_mode & 0o277
            and f.st_size == 3902,
            "permissions",
        )
        raw = os.read(fd, 3903)
        require(len(raw) == 3902, "length")
        return raw
    finally:
        os.close(fd)


def pair(root: Path) -> tuple[Vintage, Vintage]:
    CATALOGUE.check("EU", "SCA", "CLV05_MEUR", CATALOGUE.releases)

    def read(s: Spec):
        return parse(private_bytes(root / (s.vintage + ".json")), s)

    a, b = map(read, SPECS)
    require(a.updated == b.updated and a.title == b.title, "editions")
    return a, b


def compare(a: Vintage, b: Vintage):
    require(
        (a.spec, b.spec) == SPECS and a.updated == b.updated and a.title == b.title,
        "contract",
    )
    require(
        tuple(row.quarter for row in a.rows)
        == tuple(row.quarter for row in b.rows)
        == PERIODS,
        "periods",
    )

    def format_value(x):
        return None if x is None else format(x, "f")

    changes = []
    with localcontext() as ctx:
        ctx.prec = 48
        for x, y in zip(a.rows, b.rows, strict=True):
            delta = (
                None if x.amount is None or y.amount is None else y.amount - x.amount
            )
            changes.append(
                {
                    "quarter": x.quarter,
                    "before": format_value(x.amount),
                    "after": format_value(y.amount),
                    "delta": format_value(delta),
                    "status": "missing"
                    if delta is None
                    else "revised"
                    if delta
                    else "unchanged",
                    "flags": [x.status, y.status],
                    "pointers": [x.pointer, y.pointer],
                }
            )
    return {
        "dataset": DATASET,
        "title": a.title,
        "updated": a.updated,
        "geo": a.spec.geography,
        "unit": a.spec.unit,
        "adjustment": a.spec.adjustment,
        "frequency": "Q",
        "dates": [a.spec.vintage, b.spec.vintage],
        "hashes": list(PINS),
        "received": list(ACCESS),
        "dimensions": [dict(a.dimensions), dict(b.dimensions)],
        "label_changes": [
            k
            for k, v in a.dimensions
            if dict(b.dimensions).get(k) != v and k != "revdate"
        ],
        "rows": changes,
        "revised": sum(x["status"] == "revised" for x in changes),
        "missing": sum(x["status"] == "missing" for x in changes),
        "status_changes": sum(x["flags"][0] != x["flags"][1] for x in changes),
    }


def isolated(root: Path) -> bytes:
    require(
        sys.platform == "darwin" and root.is_absolute() and root.resolve() == root,
        "environment",
    )
    try:
        p = subprocess.run(
            [
                "/usr/bin/sandbox-exec",
                "-p",
                POLICY,
                sys.executable,
                "-E",
                "-B",
                "-S",
                "-m",
                "seriesweave.pilot",
                "--worker",
                str(root),
            ],
            env={"LC_ALL": "C"},
            cwd=Path(__file__).resolve().parents[1],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=15,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        raise Fault("pilot_unavailable") from None
    require(0 < len(p.stdout) <= 65536 and digest(p.stdout) == OUTPUT_SHA, "output")
    return p.stdout


def main(args: list[str]):
    try:
        if len(args) == 1:
            result = isolated(Path(args[0]))
        elif len(args) == 2 and args[0] == "--worker":
            resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
            # Reject unconfined direct invocation before accessing either file.
            try:
                fd = os.open(os.devnull, os.O_WRONLY)
            except PermissionError:
                pass
            else:
                os.close(fd)
                raise Fault("isolation")
            result = encode(compare(*pair(Path(args[1]))))
        else:
            raise Fault("arguments")
        sys.stdout.buffer.write(result)
        return 0
    except (OSError, ValueError, RuntimeError, ArithmeticError):
        print("Private pilot unavailable", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
