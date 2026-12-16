import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from seriesweave.intake import Fault, fixture
from seriesweave.ledger import RESTORE, STEPS, Authority, Ledger, connect


def interrupt(point):
    def inject(stage):
        if stage == point:
            raise OSError("simulated exhaustion")

    return inject


class Transactions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.auth = Authority()
        self.book = self.open()
        for i, name in enumerate("ABC"):
            self.book.receive(fixture(name), i)
        self.a = self.book.preview("A", "one", "n1", 20)

    def open(self, name="live"):
        db = connect(self.root, name)
        self.addCleanup(db.close)
        return Ledger(db, self.auth)

    def test_approval_binding_and_retry(self):
        self.assertEqual(self.book.verify(), 0)
        for field, value in (
            ("actor", "other"),
            ("parent", 1),
            ("epoch", 2),
            ("key", "B"),
            ("digest", "fake"),
            ("nonce", "x"),
            ("op", "bad'"),
            ("expires", 50),
        ):
            with self.assertRaises(Fault):
                self.book.commit(replace(self.a, **{field: value}), 1)
        with self.assertRaises(Fault):
            self.book.commit(self.a, 20)
        self.assertEqual(self.book.commit(self.a, 1), 1)
        self.assertEqual(self.book.commit(self.a, 2), 1)
        self.assertEqual(self.book.read(1), fixture("A"))
        with self.assertRaises(Fault):
            self.book.read(2)
        with self.assertRaises(Fault):
            self.book.commit(self.book.preview("B", "one", "n2", 21), 3)
        with self.assertRaises(Fault):
            self.book.commit(self.book.preview("B", "two", "n1", 21), 4)
        self.assertEqual(self.book.verify(), 1)
        self.auth.allowed = False
        with self.assertRaises(Fault):
            self.book.commit(self.a, 4)
        with self.assertRaises(Fault):
            self.book.read(1)

    def test_every_boundary(self):
        for step in STEPS:
            with self.subTest(step=step), self.assertRaises(OSError):
                self.book.commit(self.a, 1, interrupt(step))
            self.assertEqual(self.book.verify(), 0)
        with self.assertRaises(OSError):
            self.book.commit(self.a, 1, interrupt("reply"))
        self.assertEqual(self.book.verify(), 1)
        self.assertEqual(self.book.commit(self.a, 2), 1)

    def test_competing_writer_and_inbox(self):
        other = self.open()
        stale = other.preview("B", "two", "n2", 20)
        self.book.commit(self.a, 1)
        with self.assertRaises(Fault):
            other.commit(stale, 2)
        other.commit(other.preview("B", "two", "n2", 20), 2)
        with self.assertRaises(Fault):
            other.deliver(2)
        with self.assertRaises(OSError):
            other.deliver(1, interrupt("effect"))
        self.assertTrue(self.book.deliver(1))
        self.assertFalse(other.deliver(1))
        self.assertTrue(self.book.deliver(2))
        self.book.commit(self.book.preview("A", "undo", "n3", 20), 3)
        self.assertEqual(
            [self.book.read(i) for i in (1, 2, 3)], list(map(fixture, "ABA"))
        )

    def test_live_lock(self):
        other = self.open()
        self.book.db.execute("BEGIN IMMEDIATE")
        with self.assertRaises(sqlite3.OperationalError):
            other.commit(self.a, 1)
        self.book.db.rollback()
        self.assertEqual(other.verify(), 0)

    def test_corrupt_history(self):
        self.book.commit(self.a, 1)
        with self.assertRaises(sqlite3.IntegrityError):
            self.book.db.execute("DELETE FROM commits")
        self.book.db.execute("DROP TRIGGER commits_fixed")
        self.book.db.execute("UPDATE commits SET seal='bad'")
        with self.assertRaises(Fault):
            self.book.read(1)

    def test_termination(self):
        self.book.db.close()
        program = """import os,sys
from pathlib import Path
from seriesweave.ledger import Ledger, Authority, connect
b=Ledger(connect(Path(sys.argv[1]),'live'),Authority())
p=b.preview('A','one','n1',20)
def fail(stage):
    if stage==sys.argv[2]:
        if stage=="reply":
            os.write(1,b.auth.root.encode("ascii"))
        os._exit(71)
b.commit(p,1,fail)
"""
        for phase, expected in (("history", 0), ("reply", 1)):
            p = subprocess.run(
                [
                    sys.executable,
                    "-E",
                    "-B",
                    "-S",
                    "-c",
                    program,
                    str(self.root),
                    phase,
                ],
                cwd=Path(__file__).resolve().parents[1] / "src",
                timeout=8,
                stdout=subprocess.PIPE,
                check=False,
            )
            self.assertEqual(p.returncode, 71)
            reopened = self.open()
            if expected:
                # A crash after commit must fail closed without the simulated receipt.
                with self.assertRaisesRegex(Fault, "checkpoint_mismatch"):
                    reopened.verify()
                self.assertEqual(len(p.stdout), 64)
                self.auth.latest = 1
                self.auth.root = p.stdout.decode("ascii")
                self.assertEqual(reopened.read(1), fixture("A"))
            self.assertEqual(reopened.verify(), expected)
            reopened.db.close()

    def test_paths(self):
        with self.assertRaises(Fault):
            self.open("../evil")
        os.symlink(self.root / "live.db", self.root / "backup.db")
        with self.assertRaises(Fault):
            self.open("backup")

    def test_recovery(self):
        self.book.commit(self.a, 1)
        saved = self.open("backup")
        checkpoint = self.book.backup(saved)
        for step in RESTORE:
            with self.assertRaises(OSError):
                saved.restore(self.open("restore"), checkpoint, interrupt(step))
        self.auth.allowed = False
        with self.assertRaises(Fault):
            saved.restore(self.open("restore"), checkpoint)
        self.auth.allowed = True
        recovered = self.open("restore")
        saved.restore(recovered, checkpoint)
        self.assertEqual(recovered.read(1), fixture("A"))
        with self.assertRaises(Fault):
            self.book.read(1)
        with self.assertRaises(Fault):
            self.book.commit(self.a, 2)

    def test_behind_witness(self):
        self.book.commit(self.a, 1)
        saved = self.open("backup")
        checkpoint = self.book.backup(saved)
        self.book.commit(self.book.preview("B", "two", "n2", 20), 2)
        with self.assertRaises(Fault):
            saved.restore(self.open("restore"), checkpoint)

    def test_policy_change_before_commit_and_during_restore(self):
        def withdraw(stage):
            if stage in ("precommit", "policy"):
                self.auth.allowed = False

        with self.assertRaises(Fault):
            self.book.commit(self.a, 1, withdraw)
        self.auth.allowed = True
        self.assertEqual(self.book.verify(), 0)
        self.book.commit(self.a, 1)
        saved = self.open("backup")
        point = self.book.backup(saved)
        dest = self.open("restore")
        with self.assertRaises(Fault):
            saved.restore(dest, point, withdraw)
        self.auth.allowed = True
        with self.assertRaises(Fault):
            dest.read(1)

    def test_invalid_identifier_and_noncanonical_approval(self):
        with self.assertRaises(Fault):
            self.book.preview("A", "x';--", "a", 20)
        with self.assertRaises(Fault):
            self.book.commit(replace(self.a, parent=False), 1)

    def test_tampered_event(self):
        self.book.commit(self.a, 1)
        self.book.db.execute("DELETE FROM outbox")
        with self.assertRaises(Fault):
            self.book.read(1)

    def test_database_page_quota_during_transaction(self):
        db = self.book.db
        db.executescript("""
        CREATE TABLE quota_probe(pad BLOB);
        CREATE TRIGGER force_quota AFTER INSERT ON audit
        BEGIN INSERT INTO quota_probe VALUES(zeroblob(524288)); END;
        PRAGMA max_page_count=1;
        """)
        with self.assertRaises(sqlite3.OperationalError) as error:
            self.book.commit(self.a, 1)
        self.assertEqual(error.exception.sqlite_errorcode, sqlite3.SQLITE_FULL)
        self.assertEqual(self.book.verify(), 0)
        db.execute("DROP TRIGGER force_quota")
        db.execute("PRAGMA max_page_count=8192")
        self.assertEqual(self.book.commit(self.a, 2), 1)

    def test_reject_clock_rollback(self):
        self.book.commit(self.a, 10)
        second = self.book.preview("B", "two", "n2", 11)
        with self.assertRaises(Fault):
            self.book.commit(second, 2)
