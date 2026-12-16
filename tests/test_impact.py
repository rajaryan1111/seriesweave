"""Hand-calculated oracles for the single-month, whole-item E1 contract."""

import hashlib
import json
import unittest
from dataclasses import replace
from itertools import product

from seriesweave.impact import Edition, InvalidCase, Observation, compare, verify

A = Edition(
    "A",
    (
        Observation("East", 40, "items", "A/East"),
        Observation("West", 60, "items", "A/West"),
    ),
)
B = Edition(
    "B",
    (
        Observation("East", 42, "items", "B/East"),
        Observation("West", 58, "items", "B/West"),
    ),
)


def revised(east: int, west: int) -> Edition:
    return Edition(
        "B", (replace(B.rows[0], value=east), replace(B.rows[1], value=west))
    )


class ImpactTests(unittest.TestCase):
    def test_cancellation(self) -> None:
        report = compare(A, B)
        self.assertEqual(
            [(r.name, r.delta, r.status) for r in report.observations],
            [("East", 2, "changed"), ("West", -2, "changed")],
        )
        east, total = report.outputs
        self.assertEqual(
            (east.name, east.before, east.after, east.delta, east.status),
            ("East report", 40, 42, 2, "changed"),
        )
        self.assertEqual(
            (total.name, total.before, total.after, total.delta, total.status),
            ("Total", 100, 100, 0, "unchanged"),
        )
        self.assertEqual(east.dependencies, ("East",))
        self.assertEqual(total.dependencies, ("East", "West"))
        self.assertTrue(east.reachable)
        self.assertTrue(total.reachable)
        self.assertEqual(report.outside_inventory, "unknown")
        self.assertEqual(report.accepted, A)
        self.assertEqual(report.preview, B)

    def test_non_cancelling_and_unchanged_inputs(self) -> None:
        for east, west in product((0, 39, 40, 41), (0, 59, 60, 61)):
            with self.subTest(east=east, west=west):
                local, total = compare(A, revised(east, west)).outputs
                self.assertEqual(local.reachable, east != 40)
                self.assertEqual(total.reachable, east != 40 or west != 60)
                self.assertEqual(total.after, east + west)
                self.assertEqual(total.delta, east + west - 100)
                self.assertEqual(
                    total.status, "unchanged" if east + west == 100 else "changed"
                )

    def test_exact_large_integers(self) -> None:
        value = 2**53 + 1
        self.assertEqual(compare(A, revised(value, 2)).outputs[1].after, value + 2)

    def test_order_and_replay(self) -> None:
        first = compare(A, B)
        for left, right in product((A.rows, A.rows[::-1]), (B.rows, B.rows[::-1])):
            result = compare(Edition("A", left), Edition("B", right))
            self.assertEqual(result.canonical(), first.canonical())
            self.assertEqual(result.digest(), first.digest())
        self.assertEqual(A.rows[0].value, 40)
        self.assertEqual(compare(A, B), first)

    def test_unit_conflict_blocks_every_affected_output(self) -> None:
        b = Edition("B", (replace(B.rows[0], unit="kg"), B.rows[1]))
        report = compare(A, b)
        for row in (report.observations[0], *report.outputs):
            self.assertEqual(row.status, "hold")
            self.assertIsNone(row.after)
            self.assertIsNone(row.delta)
            self.assertIn("unit_conflict:B/East", row.issues)
        self.assertEqual(report.observations[1].delta, -2)

    def test_missing_west_does_not_invalidate_east(self) -> None:
        east, total = compare(A, Edition("B", B.rows[:1])).outputs
        self.assertEqual(east.delta, 2)
        self.assertEqual((total.status, total.after, total.delta), ("hold", None, None))
        self.assertEqual(total.issues, ("missing:B/West",))
        self.assertTrue(total.reachable)

    def test_missing_previous_is_never_zero(self) -> None:
        result = compare(Edition("A", ()), B)
        for output in result.outputs:
            self.assertIsNone(output.before)
            self.assertIsNone(output.delta)
            self.assertIsNone(output.reachable)
            self.assertEqual(output.status, "hold")

    def test_duplicate_key_rejected_even_if_values_differ(self) -> None:
        with self.assertRaisesRegex(InvalidCase, "^duplicate_observation$"):
            compare(A, Edition("B", (B.rows[0], replace(B.rows[0], value=9))))

    def test_reject_invalid_domain_and_provenance(self) -> None:
        for changes in (
            {"region": "North"},
            {"unit": ""},
            {"value": -1},
            {"value": True},
            {"value": 1.5},
            {"value": 10**60},
            {"source": "A/East"},
            {"source": "B/West"},
        ):
            with self.subTest(changes=changes), self.assertRaises(InvalidCase):
                compare(A, Edition("B", (replace(B.rows[0], **changes),)))
        with self.assertRaises(InvalidCase):
            compare(B, A)

    def test_verifier_rejects_rehashed_changes_to_evidence_or_graph(self) -> None:
        report = compare(A, B)
        original = report.canonical()
        self.assertTrue(verify(A, B, original, report.digest()))
        self.assertFalse(verify(A, B, original, "0" * 64))
        self.assertFalse(verify(A, revised(41, 59), original, report.digest()))
        for field, replacement in (
            ("dependencies", ["East", "East"]),
            ("dependencies", ["Total"]),
            ("dependencies", ["West", "North"]),
            ("after", 101),
        ):
            edited = json.loads(original)
            edited["outputs"][1][field] = replacement
            data = json.dumps(edited, sort_keys=True, separators=(",", ":")).encode()
            self.assertFalse(verify(A, B, data, hashlib.sha256(data).hexdigest()))

    def test_bad_internal_dependencies_fail_closed(self) -> None:
        from unittest.mock import patch

        for deps in (
            (),
            ("East",),
            ("East", "East"),
            ("East", "North"),
            ("East", "Total"),
        ):
            registry = (("East report", ("East",)), ("Total", deps))
            with (
                self.subTest(deps=deps),
                patch("seriesweave.impact.OUTPUTS", registry),
                self.assertRaisesRegex(InvalidCase, "^invalid_dependencies$"),
            ):
                compare(A, B)

    def test_source_substitution_with_a_fresh_digest_is_rejected(self) -> None:
        original = compare(A, B).canonical()
        edited = original.replace(b"B/East", b"A/East")
        self.assertNotEqual(original, edited)
        self.assertFalse(verify(A, B, edited, hashlib.sha256(edited).hexdigest()))
