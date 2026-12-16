"""Pure impact calculation for a complete, disjoint two-region partition."""

import hashlib
import json
from dataclasses import asdict, dataclass
from typing import Literal

REGIONS = ("East", "West")
UNIT = "items"
# Fixed output inventory. Each output adds its input regions exactly once.
OUTPUTS = (("East report", ("East",)), ("Total", REGIONS))


class InvalidCase(ValueError):
    """Only stable diagnostic codes, never the rejected value."""


@dataclass(frozen=True, slots=True)
class Observation:
    region: str
    value: int
    unit: str
    source: str


@dataclass(frozen=True, slots=True)
class Edition:
    key: str
    rows: tuple[Observation, ...]


@dataclass(frozen=True, slots=True)
class Impact:
    name: str
    dependencies: tuple[str, ...]
    before: int | None
    after: int | None
    delta: int | None
    status: Literal["changed", "unchanged", "hold"]
    reachable: bool | None
    issues: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Report:
    accepted: Edition
    preview: Edition
    observations: tuple[Impact, ...]
    outputs: tuple[Impact, ...]
    period: str = "2026-01"
    unit: str = UNIT
    outside_inventory: str = "unknown"
    schema: str = "seriesweave.e1.v1"

    def canonical(self) -> bytes:
        return json.dumps(asdict(self), sort_keys=True, separators=(",", ":")).encode()

    def digest(self) -> str:
        return hashlib.sha256(self.canonical()).hexdigest()


def _index(edition: Edition, key: str) -> dict[str, Observation]:
    # The fixed month and measure make region the stable key across editions.
    if (
        type(edition) is not Edition
        or type(edition.key) is not str
        or edition.key != key
    ):
        raise InvalidCase("invalid_edition")
    if type(edition.rows) is not tuple:
        raise InvalidCase("invalid_rows")
    found: dict[str, Observation] = {}
    for row in edition.rows:
        if (
            type(row) is not Observation
            or type(row.region) is not str
            or row.region not in REGIONS
        ):
            raise InvalidCase("invalid_region")
        if row.region in found:
            raise InvalidCase("duplicate_observation")
        if type(row.value) is not int or not 0 <= row.value < 10**18:
            raise InvalidCase("invalid_count")
        if type(row.unit) is not str or row.unit not in (UNIT, "kg"):
            raise InvalidCase("invalid_unit")
        if type(row.source) is not str or row.source != f"{key}/{row.region}":
            raise InvalidCase("invalid_source")
        found[row.region] = row
    return {name: found[name] for name in REGIONS if name in found}


def _sum(
    rows: dict[str, Observation], key: str, dependencies: tuple[str, ...]
) -> tuple[int | None, list[str]]:
    issues: list[str] = []
    total = 0
    for name in dependencies:
        row = rows.get(name)
        if row is None:
            issues.append(f"missing:{key}/{name}")
        elif row.unit != UNIT:
            issues.append(f"unit_conflict:{row.source}")
        else:
            total += row.value
    return (None if issues else total), issues


def compare(accepted: Edition, preview: Edition) -> Report:
    # A partition defect is a broken formula, distinct from a missing observation.
    contract = dict(OUTPUTS)
    members = contract.get("Total", ())
    if (
        len(OUTPUTS) != 2
        or contract.get("East report") != ("East",)
        or len(members) != len(REGIONS)
        or set(members) != set(REGIONS)
    ):
        raise InvalidCase("invalid_dependencies")
    left = _index(accepted, "A")
    right = _index(preview, "B")
    changed = {
        name
        for name in left.keys() & right.keys()
        if left[name].unit == right[name].unit == UNIT
        and left[name].value != right[name].value
    }

    def assess(name: str, dependencies: tuple[str, ...]) -> Impact:
        before, a = _sum(left, "A", dependencies)
        after, b = _sum(right, "B", dependencies)
        # A changed input can reach a held output even when its effect is unknown.
        reached = not changed.isdisjoint(dependencies)
        if before is None or after is None:
            return Impact(
                name,
                dependencies,
                before,
                after,
                None,
                "hold",
                True if reached else None,
                tuple(a + b),
            )
        delta = after - before
        return Impact(
            name,
            dependencies,
            before,
            after,
            delta,
            "changed" if delta else "unchanged",
            reached,
            (),
        )

    return Report(
        Edition("A", tuple(left.values())),
        Edition("B", tuple(right.values())),
        tuple(assess(region, (region,)) for region in REGIONS),
        tuple(assess(name, deps) for name, deps in OUTPUTS),
    )


def verify(accepted: Edition, preview: Edition, canonical: bytes, digest: str) -> bool:
    """Replay against trusted editions. No parsing of supplied report bytes."""
    expected = compare(accepted, preview).canonical()
    return canonical == expected and digest == hashlib.sha256(expected).hexdigest()
