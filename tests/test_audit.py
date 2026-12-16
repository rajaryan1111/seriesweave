import json
import tempfile
import unittest
from contextlib import closing
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from seriesweave.history import Timeline
from seriesweave.intake import Fault, fixture
from seriesweave.ledger import Authority, Ledger, connect
from seriesweave.match import Field, reconcile


class AuditTests(unittest.TestCase):
    def test_legacy_binding(self):
        a = fixture("A")
        for forged in (
            replace(a, digest="0" * 64),
            replace(a, facts=(replace(a.facts[0], amount=Decimal(90)), a.facts[1])),
        ):
            with self.assertRaises(Fault):
                forged.legacy()

    def test_invalid_metadata(self):
        a = Field("k", "Orders")
        with self.assertRaises(Fault):
            reconcile([a], [a], cutoff=True)
        with self.assertRaises(Fault):
            reconcile([a], [a], cutoff=json.loads("7000.5"))
        with self.assertRaises(Fault):
            Timeline().notice(1, "2025-15")

    def test_damaged_receipts_block_writes(self):
        with (
            tempfile.TemporaryDirectory() as d,
            closing(connect(Path(d).resolve())) as db,
        ):
            l = Ledger(db, Authority())
            l.receive(fixture("A"), 1)
            db.execute(
                "INSERT INTO receipts(id,received,hash,status) VALUES('A',2,'wrong','duplicate')"
            )
            with self.assertRaises(Fault):
                l.receive(fixture("B"), 3)
            self.assertEqual(
                db.execute("SELECT COUNT(*) FROM editions").fetchone(), (1,)
            )

    def test_stale_receipt_time(self):
        with (
            tempfile.TemporaryDirectory() as d,
            closing(connect(Path(d).resolve())) as db,
        ):
            l = Ledger(db, Authority())
            l.receive(fixture("A"), 5)
            with self.assertRaises(Fault):
                l.receive(fixture("C"), 3)
