"""Trusted authored editions. CSV and a JSON array with one object per line."""

import json
import re
from dataclasses import dataclass, field
from decimal import Decimal, localcontext

from .intake import Fault, digest, require

SOURCES = {
    "transit": ("Halcyon Transit", "Ridership", "trips", "CSV"),
    "grid": ("Arden Grid", "Energy", "MWh", "JSON"),
}
DISTRICTS = {"Elm": "North", "Ridge": "North", "Bank": "South", "Cove": "South"}
PERIODS = tuple(f"2026-{i:02}" for i in range(1, 7))
BASE = ("agency", "release", "edition", "schema", "period", "area", "unit")
SCHEMAS = {"v1": (*BASE, "count", "flag"), "v2": (*BASE, "amount", "state")}
LEVELS = {**DISTRICTS, "North": "Network", "South": "Network"}
PINS = {
    "transit1": "908deca8f2fc55f13fd292958b1dbdb3d59c1bf9f3a738ba04075b38a0664480",
    "transit2": "0ca7f210f92ff676fcaa4fdd5f69a10d7c75204e6fe47cd62cf2f05e53f9a260",
    "transit3": "98c2b0f6cba61f23b9ff87356e37c9c14d7cc175b1a6bd4b624c56d8d5b0ab47",
    "grid1": "e37881d57d1c79cf2647d1e0719740c6d56320e867cfdcceada1cee90ddd9c6c",
    "grid2": "8ffcb294b258583797279833ae7e9a0e231a85451c6eeb42b7c9f6a6640e74cf",
    "grid3": "091311488343fd2807ad198994e5319c52d462147c7cf5ace9d19ebe2c5a095e",
}


@dataclass(frozen=True)
class Point:
    period: str
    district: str
    value: Decimal | None
    state: str
    start: int
    end: int


@dataclass(frozen=True)
class Release:
    source: str
    edition: int
    schema: str
    published: str
    unit: str
    rows: tuple[Point, ...]
    sha: str
    raw: bytes


def raw(source: str, edition: int) -> bytes:
    require(source in SOURCES and type(edition) is int and 1 <= edition <= 3, "release")
    agency, _, unit, fmt = SOURCES[source]
    schema = "v1" if edition == 1 else "v2"
    lines = []
    for month, period in enumerate(PERIODS):
        for j, area in enumerate(DISTRICTS):
            code = "Harbor" if area == "Bank" and edition == 1 else area
            value = (1240, 970, 1560, 830)[j] + (0, 95, 42, 180, 127, 231)[month] * (
                1 + j % 2
            )
            state = "reported"
            if source == "transit":
                if edition >= 2 and month == 5:
                    value += (120, 0, -120, 0)[j]
                if edition >= 2 and month == 3 and j == 1:
                    value += 35
                if edition == 3 and month == 5 and j == 3:
                    value += 45
                text = str(value)
            else:
                text = f"{value // 10}.{25 if edition > 1 and j == 0 else 0:02}"
                if edition == 2 and j == 2 and month == 5:
                    state = "suppressed"
                if edition == 1 and j == 1 and month == 1:
                    state = "missing"
                if state != "reported":
                    text = "NA"
            cells = (
                agency,
                f"2026-07-{edition * 7:02}",
                str(edition),
                schema,
                period,
                code,
                unit,
                text,
                state,
            )
            lines.append(
                ",".join(cells)
                if fmt == "CSV"
                else json.dumps(
                    dict(zip(SCHEMAS[schema], cells, strict=True)),
                    separators=(",", ":"),
                )
            )
    if fmt == "CSV":
        return (",".join(SCHEMAS[schema]) + "\n" + "\n".join(lines) + "\n").encode()
    return ("[\n" + ",\n".join(lines) + "\n]\n").encode()


def _object(data: bytes) -> dict[str, str]:
    try:
        row = json.loads(data.decode("utf8"))
    except (ValueError, RecursionError):
        raise Fault("json") from None
    require(
        type(row) is dict
        and all(type(v) is str for v in row.values())
        and json.dumps(row, separators=(",", ":")).encode() == data,
        "json_shape",
    )
    return row


def parse(source: str, data: bytes) -> Release:
    require(
        source in SOURCES
        and 0 < len(data) <= 65536
        and data.endswith(b"\n")
        and data.isascii(),
        "envelope",
    )
    agency, _, unit, fmt = SOURCES[source]
    lines = data[:-1].split(b"\n")
    require(
        len(lines) == 25 + (fmt == "JSON") and all(len(line) <= 1024 for line in lines),
        "shape",
    )
    if fmt == "JSON":
        require(lines[0] == b"[" and lines[-1] == b"]", "json_frame")
        lines.pop()
    offset = len(lines[0]) + 1
    records = {}
    meta = None
    for i, line in enumerate(lines[1:], 1):
        if fmt == "CSV":
            keys = tuple(lines[0].decode().split(","))
            values = line.decode().split(",")
            require(len(keys) == len(values), "width")
            row = dict(zip(keys, values, strict=True))
        else:
            require(line.endswith(b",") == (i < 24), "json_separator")
            row = _object(line.removesuffix(b","))
            keys = tuple(row)
        version = row.get("schema", "")
        require(version in SCHEMAS and keys == SCHEMAS[version], "schema")
        identity = tuple(row[k] for k in BASE[:4])
        require(meta is None or identity == meta, "mixed")
        meta = identity
        require(
            row["agency"] == agency
            and row["unit"] == unit
            and row["edition"] in ("1", "2", "3"),
            "scope",
        )
        number = int(row["edition"])
        require(
            row["release"] == f"2026-07-{number * 7:02}"
            and version == ("v1" if number == 1 else "v2"),
            "version",
        )
        area = row["area"]
        if version == "v1":
            require(area != "Bank", "class")
            if area == "Harbor":
                area = "Bank"
        period = row["period"]
        key = (period, area)
        require(
            period in PERIODS and area in DISTRICTS and key not in records,
            "coordinates",
        )
        amount, state = row[keys[-2]], row[keys[-1]]
        if state == "reported":
            suffix = r"\.[0-9]{2}" if unit == "MWh" else ""
            require(
                bool(re.fullmatch(r"(0|[1-9][0-9]{0,17})" + suffix, amount)),
                "precision",
            )
            value = Decimal(amount)
        else:
            require(
                state in ("missing", "suppressed") and amount == "NA", "missingness"
            )
            value = None
        records[key] = Point(
            period, area, value, state, offset, offset + len(line.removesuffix(b","))
        )
        offset += len(line) + 1
    if meta is None:
        raise Fault("empty")
    return Release(
        source,
        int(meta[2]),
        meta[3],
        meta[1],
        unit,
        tuple(records[k] for k in sorted(records)),
        digest(data),
        data,
    )


def read(source: str, edition: int) -> Release:
    data = raw(source, edition)
    require(digest(data) == PINS.get(f"{source}{edition}"), "pin")
    return parse(source, data)


@dataclass
class History:
    versions: tuple[Release, ...] = ()
    receipts: list[tuple[str, str]] = field(default_factory=list)

    def add(self, x: Release) -> str:
        require(len(self.receipts) < 256 and parse(x.source, x.raw) == x, "provenance")
        require(not self.versions or self.versions[0].source == x.source, "publisher")
        old = next((v for v in self.versions if v.edition == x.edition), None)
        status = "stored" if not old else "duplicate" if x == old else "conflict"
        if not old:
            self.versions = (*self.versions, x)
        self.receipts.append((x.sha, status))
        return status

    def at(self, seq: int) -> Release:
        require(type(seq) is int and 1 <= seq <= len(self.versions), "cutoff")
        return self.versions[seq - 1]


def archive(source: str) -> History:
    h = History()
    for i in (1, 2, 3):
        h.add(read(source, i))
    return h


def changes(a: Release, b: Release):
    return {
        "from": a.schema,
        "to": b.schema,
        "renamed": ["count → amount", "flag → state"] if a.schema != b.schema else [],
        "classification": ["Harbor → Bank (South)"] if a.schema != b.schema else [],
    }


def compare(a: Release, b: Release) -> list[dict]:
    require(
        a.source == b.source
        and a.edition < b.edition
        and a == parse(a.source, a.raw)
        and b == parse(b.source, b.raw),
        "pair",
    )
    result = []

    def text(v: Decimal | None):
        return None if v is None else format(v.normalize(), "f")

    with localcontext() as ctx:
        ctx.prec = 32
        for period in PERIODS:
            pairs = {
                x.district: (x, y)
                for x, y in zip(a.rows, b.rows, strict=True)
                if x.period == period
            }
            for label in (*LEVELS, "Network"):
                children = [d for d, parent in LEVELS.items() if parent == label]
                leaves = [d for d in DISTRICTS if label in (d, DISTRICTS[d], "Network")]
                old, new = Decimal(0), Decimal(0)
                causes = set()
                spans = []
                reachable = False
                for d in leaves:
                    x, y = pairs[d]
                    if x.value is None or y.value is None:
                        causes.update({x.state, y.state} - {"reported"})
                    else:
                        old += x.value
                        new += y.value
                        reachable |= x.value != y.value
                    spans.append([d, x.start, x.end, y.start, y.end])
                result.append(
                    {
                        "period": period,
                        "name": label,
                        "children": children,
                        "before": None if causes else text(old),
                        "after": None if causes else text(new),
                        "delta": None if causes else text(new - old),
                        "reachable": reachable if reachable or not causes else None,
                        "status": "unresolved"
                        if causes
                        else "changed"
                        if old != new
                        else "unchanged",
                        "issues": sorted(causes),
                        "spans": spans,
                    }
                )
    return result
