"""RC transaction ownership and journal-witness regression tests."""

import sqlite3
import tempfile
import unittest
from pathlib import Path

from seriesweave.desk import Desk
from seriesweave.intake import Fault
from seriesweave.ledger import connect


def event(revision: int) -> dict:
    return {
        "source": "transit",
        "edition": 2,
        "revision": revision,
        "scope": "Elm" if revision == 0 else "edition",
        "op": f"record{revision}",
        "choice": "approve",
    }


class TransactionOwnership(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.db = connect(self.root)
        self.addCleanup(self.db.close)
        self.desk = Desk(self.db)

    def test_constructor_preserves_pending_write(self):
        self.db.execute("CREATE TABLE sentinel(v INTEGER)")
        self.db.execute("BEGIN")
        self.db.execute("INSERT INTO sentinel VALUES(1)")
        with self.assertRaisesRegex(Fault, "transaction_active"):
            Desk(self.db)
        self.assertTrue(self.db.in_transaction)
        self.db.rollback()
        self.assertEqual(self.db.execute("SELECT * FROM sentinel").fetchall(), [])

    def test_nested_calls_cannot_rollback_caller(self):
        for fn in (
            self.desk.log,
            self.desk.checkpoint,
            self.desk.rehearse,
            lambda: self.desk.record(event(0)),
        ):
            with self.subTest(fn=fn):
                self.db.execute("BEGIN")
                try:
                    with self.assertRaisesRegex(Fault, "transaction_active"):
                        fn()
                    self.assertTrue(self.db.in_transaction)
                finally:
                    self.db.rollback()

    def test_same_revision_different_witness(self):
        before = self.desk.checkpoint()
        other = connect(self.root)
        self.addCleanup(other.close)
        Desk(other).record(event(0))
        with self.assertRaisesRegex(Fault, "witness"):
            self.desk.record_at(event(1), before)
        current = self.desk.checkpoint()
        with self.assertRaisesRegex(Fault, "witness"):
            self.desk.record_at(event(1), (1, "0" * 64))
        self.assertEqual(current, self.desk.checkpoint())
        seq, after = self.desk.record_at(event(1), current)
        self.assertEqual((seq, after), (2, self.desk.checkpoint()))
        self.assertEqual(self.desk.record_at(event(0), after), (1, after))

    def test_invalid_connection_mode(self):
        if hasattr(sqlite3.Connection, "autocommit"):
            self.db.autocommit = True
            with self.assertRaisesRegex(Fault, "transaction_mode"):
                self.desk.record(event(0))
