"""Closed fictional CSV contract. Public selectors never resolve filesystem paths."""

import csv
import hashlib
import re
import sqlite3
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from pathlib import Path

from .impact import Edition, Observation


class Fault(ValueError):
    """Bounded public diagnostic code."""


def require(ok: bool, code: str) -> None:
    if not ok:
        raise Fault(code)


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


COMMON = (
    "schema",
    "publisher",
    "edition",
    "release",
    "period",
    "measure",
    "region",
    "unit",
)
HEADERS = {"v1": (*COMMON, "count", "flag"), "v2": (*COMMON, "quantity", "note")}
CATALOG = {
    "A": b"""schema,publisher,edition,release,period,measure,region,unit,count,flag
v1,Fable,A,2026-02-01,2026-01,orders,East,items,40,initial
v1,Fable,A,2026-02-01,2026-01,orders,West,items,60,initial
""",
    "B": b"""schema,publisher,edition,release,period,measure,region,unit,quantity,note
v2,Fable,B,2026-02-03,2026-01,orders,East,items,42.00,revision
v2,Fable,B,2026-02-03,2026-01,orders,West,items,58.00,revision
""",
    "C": b"""schema,publisher,edition,release,period,measure,region,unit,quantity,note
v2,Fable,C,2026-02-05,2026-01,orders,East,items,45.00,revision
v2,Fable,C,2026-02-05,2026-01,orders,West,items,58.00,revision
""",
}
PINS = {
    "A": "4dbc7c3e5c7a68fc9ed3b3848cf84624b001b22f386cbc2530607d0725ae15a8",
    "B": "6163b75dce528c7bb0b9bdbf9420eb74eeb8780f01bf24a811dae3ed358c041d",
    "C": "760018e5b4e30be6a21cd7204f8bc94a8194a08569092a60ee9de2fd36db4e82",
}


@dataclass(frozen=True, slots=True)
class Fact:
    region: str
    unit: str
    amount: Decimal
    note: str
    start: int
    end: int


@dataclass(frozen=True, slots=True)
class Snapshot:
    schema: str
    publisher: str
    key: str
    release: date
    period: str
    measure: str
    facts: tuple[Fact, ...]
    raw: bytes
    digest: str

    def legacy(self) -> Edition:
        require(decode(self.raw) == self, "invalid_evidence")
        require(
            self.period == "2026-01"
            and self.measure == "orders"
            and all(
                f.note != "suppressed" and f.amount == f.amount.to_integral_value()
                for f in self.facts
            ),
            "incompatible_measure",
        )
        return Edition(
            self.key,
            tuple(
                Observation(f.region, int(f.amount), f.unit, f"{self.key}/{f.region}")
                for f in self.facts
            ),
        )


def decode(raw: bytes) -> Snapshot:
    """Testable decoder for the single-line, unquoted subset of UTF-8 CSV."""
    require(0 < len(raw) <= 16 * 1024**2 and raw.count(b"\n") <= 10001, "file_limit")
    require(
        raw.endswith(b"\n") and b'"' not in raw and b"\r" not in raw, "invalid_dialect"
    )
    fields: tuple[str, ...] = ()
    meta: tuple[str, ...] = ()
    facts: dict[str, Fact] = {}
    offset = 0
    for i, line in enumerate(raw[:-1].split(b"\n")):
        require(
            i <= 10000 and line.count(b",") < 16 and len(line) <= 16 * 32769,
            "shape_limit",
        )
        try:
            cells = tuple(
                next(
                    csv.reader(
                        [line.decode("utf-8")], strict=True, quoting=csv.QUOTE_NONE
                    )
                )
            )
        except (UnicodeError, csv.Error, StopIteration):
            raise Fault("invalid_csv") from None
        require(
            len(cells) == 10 and all(0 < len(c.encode()) <= 32768 for c in cells),
            "invalid_width",
        )
        if i == 0:
            require(cells in HEADERS.values(), "invalid_header")
            fields = cells
        else:
            (
                schema,
                publisher,
                key,
                release,
                period,
                measure,
                region,
                unit,
                value,
                note,
            ) = cells
            require(
                HEADERS.get(schema) == fields
                and publisher == "Fable"
                and measure == "orders",
                "invalid_schema",
            )
            require(
                re.fullmatch("[A-Z][A-Z0-9]{0,11}", key) is not None
                and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", release) is not None,
                "invalid_identity",
            )
            require(
                re.fullmatch("[0-9]{4}-[0-9]{2}", period) is not None, "invalid_period"
            )
            require(not meta or meta == cells[:6], "mixed_edition")
            meta = cells[:6]
            require(
                re.fullmatch("[A-Za-z][A-Za-z0-9]{0,31}", region) is not None
                and region not in facts,
                "invalid_region",
            )
            require(
                unit in ("items", "kg")
                and note in ("initial", "revision", "suppressed"),
                "invalid_metadata",
            )
            suffix = r"\.[0-9]{2}" if schema == "v2" else ""
            require(
                re.fullmatch(r"(0|[1-9][0-9]{0,17})" + suffix, value) is not None,
                "invalid_number",
            )
            facts[region] = Fact(
                region, unit, Decimal(value), note, offset, offset + len(line)
            )
        offset += len(line) + 1
    if len(meta) != 6:
        raise Fault("empty_edition")
    try:
        when = date.fromisoformat(meta[3])
        require(date.fromisoformat(meta[4] + "-01") <= when, "invalid_period")
    except ValueError:
        raise Fault("invalid_date") from None
    return Snapshot(
        meta[0],
        meta[1],
        meta[2],
        when,
        meta[4],
        meta[5],
        tuple(facts.values()),
        raw,
        digest(raw),
    )


def drift(a: Snapshot, b: Snapshot) -> dict[str, list[str]]:
    x, y = HEADERS[a.schema], HEADERS[b.schema]
    types = {"v1": "integer", "v2": "decimal"}
    return {
        "added": [y[-1]] if x != y else [],
        "removed": [x[-1]] if x != y else [],
        "renamed": [f"{x[-2]} -> {y[-2]}"] if x != y else [],
        "changed": [f"{y[-2]}: {types[a.schema]} -> {types[b.schema]}"]
        if x != y
        else [],
    }


def fixture(key: str, expected: str | None = None) -> Snapshot:
    require(key in CATALOG, "unknown_fixture")
    raw = CATALOG[key]
    require(
        digest(raw) == PINS[key] and (expected is None or expected == PINS[key]),
        "pin_mismatch",
    )
    result = decode(raw)
    require(result.key == key, "invalid_identity")
    return result


def worker(key: str) -> Snapshot:
    require(key in PINS, "unknown_fixture")
    try:
        run = subprocess.run(
            [sys.executable, "-E", "-B", "-S", "-m", "seriesweave.intake", key],
            cwd=Path(__file__).resolve().parents[1],
            env={"LC_ALL": "C"},
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=10,
            check=True,
        )
    except (subprocess.SubprocessError, OSError):
        raise Fault("worker_failure") from None
    require(digest(run.stdout) == PINS[key], "pin_mismatch")
    return decode(run.stdout)


class Intake:
    """The immutable blob is authoritative. Re-derive typed records on every read."""

    def __init__(self, db: sqlite3.Connection):
        self.db = db
        require(not db.in_transaction, "busy")
        db.executescript("""
        PRAGMA foreign_keys=ON;
        PRAGMA trusted_schema=OFF;
        CREATE TABLE IF NOT EXISTS editions(
            id TEXT PRIMARY KEY NOT NULL, hash TEXT NOT NULL, raw BLOB NOT NULL
        ) STRICT;
        CREATE TABLE IF NOT EXISTS receipts(
            seq INTEGER PRIMARY KEY,id TEXT NOT NULL REFERENCES editions(id),
            received INTEGER NOT NULL CHECK(received>=0), hash TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('stored','duplicate','conflict'))
        ) STRICT;
        CREATE TRIGGER IF NOT EXISTS receipt_fixed BEFORE UPDATE ON receipts
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS receipt_kept BEFORE DELETE ON receipts
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS immutable BEFORE UPDATE ON editions
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS retain BEFORE DELETE ON editions
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        """)
        require(db.execute("PRAGMA foreign_keys").fetchone() == (1,), "foreign_keys")

    def read(self, key: str) -> Snapshot:
        row = self.db.execute(
            "SELECT hash,raw FROM editions WHERE id=?", (key,)
        ).fetchone()
        require(row is not None, "not_found")
        require(digest(row[1]) == row[0], "corrupt_edition")
        result = decode(row[1])
        require(result.key == key, "invalid_identity")
        return result

    def receive(self, snap: Snapshot, received: int) -> str:
        require(decode(snap.raw) == snap, "invalid_evidence")
        require(type(received) is int and 0 <= received < 2**63, "invalid_time")
        db = self.db
        with db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT hash FROM editions WHERE id=?", (snap.key,)
            ).fetchone()
            if row:
                old = self.read(snap.key)
                state = "duplicate" if old.raw == snap.raw else "conflict"
            else:
                db.execute(
                    "INSERT INTO editions VALUES(?,?,?)",
                    (snap.key, snap.digest, snap.raw),
                )
                state = "stored"
            db.execute(
                "INSERT INTO receipts(id,received,hash,status) VALUES(?,?,?,?)",
                (snap.key, received, snap.digest, state),
            )
        return state


if __name__ == "__main__":
    import resource

    resource.setrlimit(resource.RLIMIT_CPU, (15, 15))

    if len(sys.argv) != 2 or sys.argv[1] not in PINS:
        sys.exit(2)
    if len(CATALOG[sys.argv[1]]) > 65536:
        sys.exit(2)
    parsed = fixture(sys.argv[1])
    # Only trusted pins. Check peak before export, not an OS memory sandbox.
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if rss * (1 if sys.platform == "darwin" else 1024) > 512 * 1024**2:
        sys.exit(2)
    sys.stdout.buffer.write(parsed.raw)
