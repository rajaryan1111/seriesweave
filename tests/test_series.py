import unittest
from dataclasses import replace
from decimal import Decimal

from seriesweave.intake import Fault
from seriesweave.series import History, archive, changes, compare, parse, raw, read


class SeriesTests(unittest.TestCase):
    def test_roundtrip(self):
        for k in ("transit", "grid"):
            h = archive(k)
            self.assertEqual(h, archive(k))
            for i in (1, 2, 3):
                x = h.at(i)
                self.assertEqual(len(x.rows), 24)
                self.assertEqual(parse(k, x.raw), x)
                for row in x.rows:
                    self.assertIn(row.period.encode(), x.raw[row.start : row.end])
            self.assertTrue(changes(h.at(1), h.at(2))["renamed"])
            self.assertFalse(changes(h.at(2), h.at(3))["renamed"])
            self.assertEqual(h.add(h.at(2)), "duplicate")
            with self.assertRaises(Fault):
                h.at(0)
            with self.assertRaises(Fault):
                h.add(replace(h.at(3), sha="bad"))
            with self.assertRaises(Fault):
                compare(h.at(1), replace(h.at(2), rows=()))
        with self.assertRaises(Fault):
            compare(read("transit", 1), read("grid", 2))

    def test_missingness_and_delta(self):
        t = compare(read("transit", 1), read("transit", 2))
        self.assertEqual(t[-1]["status"], "unchanged")
        self.assertTrue(t[-1]["reachable"])
        self.assertEqual(t[-1]["delta"], "0")
        g = compare(read("grid", 1), read("grid", 2))
        self.assertEqual(g[-1]["status"], "unresolved")
        self.assertIsNone(g[-1]["after"])
        self.assertTrue(any(r["delta"] == "0.25" for r in g))
        self.assertNotIn("suppressed", str(read("grid", 3).rows))

    def test_corruption(self):
        a = raw("transit", 1)
        for candidate in (
            b"\xff\n",
            b"x" * 65537,
            a.replace(b"trips", b"kg"),
            a.replace(b"Elm", b"=Elm"),
            a + a.splitlines(True)[1],
            a[:-1],
            a.replace(b"2026-01", b"2026-88"),
        ):
            with self.assertRaises(Fault):
                parse("transit", candidate)
        b = raw("grid", 2)
        for candidate in (
            b.replace(b'"unit":', b'"unit":"MWh","unit":'),
            b"[" * 5000,
            b.replace(b'"MWh"', b'"kg"'),
            b.replace(b'"period"', b'"<script>"'),
        ):
            with self.assertRaises(Fault):
                parse("grid", candidate)
        for bad in ("-1", "NaN", "2.50", "3e5", "9" * 19):
            with self.assertRaises(Fault):
                parse("transit", a.replace(b"1240", bad.encode(), 1))

    def test_conflict(self):
        a = read("transit", 1)
        history = History()
        history.add(a)
        other = parse("transit", a.raw.replace(b"1240", b"1340", 1))
        self.assertEqual(history.add(other), "conflict")
        self.assertEqual(history.at(1), a)
        self.assertTrue(any(r.value == Decimal(1240) for r in a.rows))
