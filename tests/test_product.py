import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from seriesweave.intake import Fault, fixture
from seriesweave.ledger import Authority, Ledger, connect


def cli(*args: str):
    return subprocess.run(
        [sys.executable, "-E", "-S", "-B", "-m", "seriesweave", *args],
        cwd=Path(__file__).resolve().parents[1] / "src",
        capture_output=True,
        timeout=10,
        check=False,
    )


class Workflow(unittest.TestCase):
    def test_replay(self):
        a = cli("walkthrough", "--json")
        self.assertEqual((a.returncode, a.stderr), (0, b""))
        self.assertEqual(a.stdout, cli("walkthrough", "--json").stdout)
        r = json.loads(a.stdout)
        self.assertEqual(
            r["history"],
            {
                "receipt": ["A", "C", "B"],
                "release_at_end": "C",
                "feb4_known_after_two": "A",
                "feb4_known_after_three": "B",
            },
        )
        self.assertEqual(r["match"]["tie"]["status"], "ambiguous")
        self.assertEqual([d["target"] for d in r["match"]["mapping"]], ["east", "west"])
        self.assertEqual(r["recovery"]["restored"], ["A", "B"])
        self.assertEqual(r["recovery"]["after_fault"], 1)
        self.assertEqual(r["recovery"]["retry"], 2)
        self.assertTrue(r["recovery"]["fenced"])
        self.assertEqual(
            r["compare"]["sha256"], json.loads(cli("demo", "--json").stdout)["sha256"]
        )
        total = next(d for d in r["impact"] if d["name"] == "Total")
        self.assertEqual((total["status"], total["reachable"]), ("unchanged", True))
        self.assertEqual(len(total["sources"]), 4)
        for name in r:
            self.assertEqual(json.loads(cli(name, "--json").stdout), {name: r[name]})
        self.assertIn(b"unchanged", cli("walkthrough").stdout)

    def test_fixed_commands(self):
        r = cli("recovery", "../secret")
        self.assertEqual(
            (r.returncode, r.stdout, json.loads(r.stderr)),
            (2, b"", {"error": "invalid_request"}),
        )
        self.assertFalse(json.loads(cli("evaluate", "--json").stdout)["qualified"])

    def test_receipt_integrity(self):
        with (
            tempfile.TemporaryDirectory() as folder,
            closing(connect(Path(folder).resolve())) as db,
        ):
            live = Ledger(db, Authority())
            live.receive(fixture("A"), 1)
            live.receive(fixture("A"), 2)
            self.assertEqual(live.verify(), 0)
            for sql in ("UPDATE receipts SET received=3", "DELETE FROM receipts"):
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute(sql)
            db.execute(
                "INSERT INTO receipts(id,received,hash,status) VALUES('A',1,'x','duplicate')"
            )
            with self.assertRaises(Fault):
                live.verify()
