import sqlite3
import unittest
from dataclasses import replace
from hashlib import sha256

from seriesweave.impact import compare
from seriesweave.intake import CATALOG, Fault, Intake, decode, drift, fixture, worker


class IntakeTests(unittest.TestCase):
    def setUp(self):
        db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(db.close)
        self.store = Intake(db)
        self.a = fixture("A")

    def test_e1_golden_and_schema(self):
        a, b = worker("A"), worker("B")
        self.assertEqual(
            compare(a.legacy(), b.legacy()).digest(),
            "b1405a6d55e4275f190bd2a55b8aa30d43b792a154a9a3bfbc4642421c6e6d63",
        )
        self.assertEqual(
            drift(a, b),
            {
                "added": ["note"],
                "removed": ["flag"],
                "renamed": ["count -> quantity"],
                "changed": ["quantity: integer -> decimal"],
            },
        )
        for x in (a, b):
            self.assertEqual(sha256(x.raw).hexdigest(), x.digest)
            for f in x.facts:
                self.assertIn(f.region.encode(), x.raw[f.start : f.end])
        self.assertEqual(str(b.facts[0].amount), "42.00")
        self.assertEqual(b.facts[0].amount.as_tuple().exponent, -2)

    def test_storage_and_conflict(self):
        self.assertEqual(self.store.receive(self.a, 10), "stored")
        self.assertEqual(self.store.receive(self.a, 20), "duplicate")
        self.assertEqual(self.store.read("A"), self.a)
        alt = decode(self.a.raw.replace(b",40,", b",41,"))
        self.assertEqual(self.store.receive(alt, 30), "conflict")
        self.assertEqual(self.store.read("A"), self.a)
        self.assertEqual(
            self.store.db.execute("SELECT count(*) FROM receipts").fetchone()[0], 3
        )
        with self.assertRaises(Fault):
            self.store.receive(replace(self.a, digest="bad"), 40)
        with self.assertRaises(sqlite3.IntegrityError):
            self.store.db.execute("DELETE FROM editions")

    def test_invalid_bytes(self):
        raw = self.a.raw
        for bad in (
            b"",
            b"\xff",
            raw + b"\x00",
            raw.replace(b"region", b"unit"),
            raw.replace(b"region", b"unexpected"),
            raw.replace(b"East", b"West"),
            raw.replace(b"East", b"=A1"),
            raw.replace(b"East", b"X" * 32769),
            raw.replace(b"East", b'"East'),
            raw.replace(b"East", b"East,Other"),
            raw.replace(b"items", b""),
            raw.replace(b"East", b"x' OR 1=1 --"),
            b"x" * (2**24 + 1),
            raw + b"," * 100,
            raw.splitlines(True)[0] + raw.splitlines(True)[1] * 10001,
        ):
            with self.subTest(length=len(bad)), self.assertRaises(Fault):
                decode(bad)

    def test_numeric_rejections(self):
        for n in (
            b"",
            b"-0",
            b"01",
            b"1e3",
            b"1.50",
            b"NaN",
            b"9" * 40,
            b"Infinity",
            b" 2",
        ):
            with self.subTest(n=n), self.assertRaises(Fault):
                decode(self.a.raw.replace(b",40,", b"," + n + b","))

    def test_unit_and_access_boundary(self):
        with self.assertRaises(Fault):
            decode(fixture("B").raw.replace(b"42.00", b"42.01")).legacy()
        bad = decode(fixture("B").raw.replace(b"items", b"kg"))
        self.assertEqual(
            compare(self.a.legacy(), bad.legacy()).outputs[1].status, "hold"
        )
        for key in ("../A", "/tmp/symlink", "A.csv", "A\x00", "file:A", "a"):
            with self.assertRaises(Fault):
                worker(key)
        with self.assertRaises(Fault):
            fixture("A", expected="0" * 64)
        self.assertIn("B", CATALOG)

    def test_suppressed_cannot_enter_legacy_report(self):
        hidden = decode(self.a.raw.replace(b"initial", b"suppressed"))
        with self.assertRaises(Fault):
            hidden.legacy()

    def test_role_of_storage_tampering(self):
        self.store.receive(self.a, 10)
        self.store.db.execute("DROP TRIGGER immutable")
        self.store.db.execute("UPDATE editions SET hash='bad'")
        with self.assertRaises(Fault):
            self.store.read("A")

    def test_reorder_change_and_unregistered_units(self):
        for old, new in (
            (b"count,flag", b"flag,count"),
            (b"items", b"boxes"),
            (b"orders", b"returns"),
            (b"2026-01", b"2026-13"),
            (b"East", b"\xff"),
        ):
            with self.subTest(field=old), self.assertRaises(Fault):
                decode(self.a.raw.replace(old, new))

    def test_exact_region_and_value_limits(self):
        original = self.a.raw
        for n in (31, 32, 33):
            candidate = original.replace(b"East", b"R" * n)
            if n == 33:
                with self.assertRaises(Fault):
                    decode(candidate)
            else:
                self.assertEqual(decode(candidate).facts[0].region, "R" * n)
        b = fixture("B")
        raw = b.raw.replace(b"42.00", b"999999999999999999.99")
        self.assertEqual(str(decode(raw).facts[0].amount), "999999999999999999.99")
        with self.assertRaises(Fault):
            decode(raw.replace(b"999.", b"9999."))
