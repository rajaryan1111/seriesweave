import unittest
from dataclasses import replace
from decimal import Decimal

from seriesweave.intake import Fault
from seriesweave.pilot import PERIODS, PINS, SPECS, compare
from seriesweave.vintage import Point, Vintage


class AdversarialTests(unittest.TestCase):
    def test_exact_difference_and_missing(self):
        # Arithmetic unit test only. There is no simulated publisher observation file.
        a, b = (
            Vintage(
                spec,
                "Arithmetic test",
                "time",
                (),
                tuple(
                    Point(q, Decimal("999999999999999.000000000001"), None, None)
                    for q in PERIODS
                ),
            )
            for spec in SPECS
        )
        b = replace(
            b,
            rows=(
                replace(b.rows[0], amount=None),
                replace(b.rows[1], amount=Decimal("999999999999999.000000000002")),
                *b.rows[2:],
            ),
        )
        result = compare(a, b)
        self.assertIsNone(result["rows"][0]["delta"])
        self.assertEqual(result["rows"][1]["delta"], "0.000000000001")
        self.assertEqual(result["missing"], 1)
        self.assertEqual(result["revised"], 1)
        with self.assertRaises(Fault):
            compare(b, a)
        with self.assertRaises(Fault):
            compare(a, replace(b, rows=tuple(reversed(b.rows))))
        with self.assertRaises(Fault):
            compare(a, replace(b, spec=replace(b.spec, sha=PINS[0])))

    def test_bad_release_metadata(self):
        from test_h2 import check, fixture

        for updated in ("1900-01-01", "invalid", None):
            with self.assertRaises(Fault):
                check({**fixture(), "updated": updated})
        with self.assertRaises(Fault):
            check({**fixture(), "extension": {"agencyId": "foreign"}})
        with self.assertRaises(Fault):
            check({**fixture(), "value": {"0": None}})
