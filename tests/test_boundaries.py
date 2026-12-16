import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from test_desk import action

from seriesweave.desk import Desk
from seriesweave.intake import Fault
from seriesweave.ledger import connect


class BoundaryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()

    def test_process_exit(self):
        code = """import os,sys,json
from pathlib import Path
from seriesweave.ledger import connect
from seriesweave.desk import Desk
d=Desk(connect(Path(sys.argv[1])))
d.record(json.loads(sys.argv[2]),lambda: os._exit(71) if sys.argv[3]=="before" else None)
os._exit(72)
"""
        for stage, exitcode, count in [("before", 71, 0), ("after", 72, 1)]:
            r = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-E",
                    "-S",
                    "-c",
                    code,
                    str(self.root),
                    json.dumps(action()),
                    stage,
                ],
                cwd=Path(__file__).resolve().parents[1] / "src",
                check=False,
                timeout=5,
            )
            self.assertEqual(r.returncode, exitcode)
            with closing(connect(self.root)) as db:
                d = Desk(db)
                self.assertEqual(len(d.log()), count)
                if count:
                    self.assertEqual(d.record(action()), 1)

    def test_writer_exclusion_and_corruption(self):
        with closing(connect(self.root)) as db, closing(connect(self.root)) as second:
            d = Desk(db)
            s = Desk(second)
            db.execute("BEGIN IMMEDIATE")
            with self.assertRaises(sqlite3.OperationalError):
                s.record(action())
            db.rollback()
            d.record(action())
            with self.assertRaises(Fault):
                s.record({**action(), "op": "competing"})
            db.execute("UPDATE cursor_state SET seal='bad'")
            with self.assertRaises(Fault):
                s.log()
            with self.assertRaises(Fault):
                s.rehearse()

    def test_mutations(self):
        with closing(connect(self.root)) as db:
            d = Desk(db)
            for key, bad in (
                ("source", "../"),
                ("edition", True),
                ("op", "a'; DROP TABLE decisions;--"),
                ("op", "a" * 49),
                ("scope", "<script>"),
                ("scope", []),
                ("choice", "approve\n"),
                ("revision", False),
                ("source", {}),
            ):
                with self.assertRaises(Fault):
                    d.record({**action(), key: bad})
            self.assertEqual(d.log(), [])
            d.record(action())
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("DELETE FROM decisions")
            db.execute("DROP TRIGGER fixed")
            db.execute("UPDATE decisions SET body=x'00'")
            with self.assertRaises(Fault):
                d.log()

    def test_backup_link_and_sidecar(self):
        for suffix in ("-journal", "-shm", "-wal"):
            path = self.root / ("live.db" + suffix)
            path.symlink_to(self.root / "missing")
            with self.assertRaises(Fault):
                connect(self.root)
            path.unlink()
