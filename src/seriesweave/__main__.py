"""Fixed offline case names and one optional JSON switch."""

import json
import sys
from dataclasses import asdict

from .impact import Edition, InvalidCase, Observation, Report, compare

ACCEPTED = Edition(
    "A",
    (
        Observation("East", 40, "items", "A/East"),
        Observation("West", 60, "items", "A/West"),
    ),
)
EAST = Observation("East", 42, "items", "B/East")
WEST = Observation("West", 58, "items", "B/West")
CASES = {
    "demo": (EAST, WEST),
    "unit-conflict": (Observation("East", 42, "kg", "B/East"), WEST),
    "missing-west": (EAST,),
    "duplicate": (EAST, WEST, EAST),
}


def render(report: Report) -> str:
    lines = [
        f"SeriesWeave | {report.period} | whole {report.unit} | fictional",
        "A accepted -> B preview (no writes)",
        "Observations",
    ]
    left = {r.region: r for r in report.accepted.rows}
    right = {r.region: r for r in report.preview.rows}

    def source(row: Observation | None) -> str:
        return "missing" if row is None else f"{row.source}={row.value} {row.unit}"

    for change in report.observations:
        old = source(left.get(change.name))
        new = source(right.get(change.name))
        reason = (
            ", ".join(change.issues) if change.delta is None else f"{change.delta:+d}"
        )
        lines.append(f"  {old} -> {new} | {change.status} ({reason})")

    lines.append("Registered outputs")
    for output in report.outputs:
        label = f"{output.name} [{', '.join(output.dependencies)}]"
        if output.delta is None:
            lines.append(f"  {label} | hold ({', '.join(output.issues)})")
            continue
        old = " + ".join(str(left[d].value) for d in output.dependencies)
        new = " + ".join(str(right[d].value) for d in output.dependencies)
        if len(output.dependencies) > 1:
            old += f" = {output.before}"
            new += f" = {output.after}"
        reach = "reachable" if output.reachable else "unaffected"
        lines.append(
            f"  {label}: {old} -> {new} | {reach}, {output.status} ({output.delta:+d})"
        )
    lines.append(f"Copies outside inventory: {report.outside_inventory}")
    lines.append(f"SHA-256: {report.digest()}")
    return "\n".join(lines)


def main(args: list[str]) -> int:
    try:
        machine = args[-1:] == ["--json"]
        selectors = args[:-1] if machine else args
        case = selectors[0] if selectors else "demo"
        if len(selectors) == 1 and case in (
            "flagship",
            "walkthrough",
            "ingest",
            "compare",
            "match",
            "history",
            "impact",
            "provenance",
            "recovery",
            "evaluate",
        ):
            from .product import execute

            return execute(case, machine)
        if len(selectors) > 1 or case not in CASES:
            raise InvalidCase("invalid_request")
        report = compare(ACCEPTED, Edition("B", CASES[case]))
    except InvalidCase as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2

    if machine:
        print(
            json.dumps(
                {"report": asdict(report), "sha256": report.digest()},
                sort_keys=True,
                separators=(",", ":"),
            )
        )
    else:
        print(render(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
