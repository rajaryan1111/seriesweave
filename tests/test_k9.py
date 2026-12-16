import sqlite3
import unittest
from contextlib import closing
from unittest.mock import patch

from seriesweave.alignment import snapshot
from seriesweave.desk import Desk, benchmark
from seriesweave.flow import reconcile
from seriesweave.intake import Fault
from seriesweave.scale import decompose, workload


class WorkbenchEvidence(unittest.TestCase):
    def test_report(self):
        evidence = benchmark()[-1]["classification"]
        self.assertEqual(evidence["controls"]["code"]["miss"], 1)
        self.assertEqual(evidence["controls"]["blend"]["uncovered"], 1)
        sparse, bridged = evidence["cases"]
        self.assertEqual(sparse["solved"], 2460)
        self.assertEqual(sparse["held"], 0)
        self.assertEqual(bridged["held"], 2490)
        self.assertEqual(bridged["solved"], 0)
        self.assertIsNone(bridged["objective"])

    def test_solver_fault_blocks_write(self):
        initial = snapshot([])
        a, b, w = workload(25, 25)
        w["19", "20"] = 1
        held = decompose(a, b, w)
        with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
            desk = Desk(db)
            request = {
                "scope": "05-50",
                "source": "lumen",
                "edition": 2,
                "choice": "approve",
                "op": "hold",
                "revision": 0,
                "feedback": {
                    "view": initial["view"],
                    "version": 1,
                    "reason": "identity",
                },
            }
            with (
                patch("seriesweave.alignment.decompose", return_value=held),
                self.assertRaisesRegex(Fault, "review_hold"),
            ):
                desk.record(request)
            self.assertEqual(desk.log(), [])
            self.assertEqual(snapshot([]), initial)
            self.assertEqual(desk.record(request), 1)
            self.assertTrue(desk.rehearse()["restored"])

    def test_original_parity(self):
        def compare(*args):
            output = decompose(*args)
            self.assertEqual(output.fit, reconcile(*args))
            return output

        with patch("seriesweave.alignment.decompose", side_effect=compare) as call:
            initial = snapshot([])
            self.assertTrue(call.called)
            for row in initial["rows"]:
                for choice in ("approve", "reject"):
                    snapshot(
                        [{"source": "lumen", "scope": row["id"], "choice": choice}]
                    )
