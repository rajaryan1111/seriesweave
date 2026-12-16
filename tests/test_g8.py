import unittest
from unittest.mock import patch

from seriesweave.desk import review
from seriesweave.flagship import demonstrate, transcript
from seriesweave.intake import Fault, digest
from seriesweave.learning import encode


class IntegratedWorkflow(unittest.TestCase):
    def test_sealed_views_and_rejection(self):
        run = demonstrate()
        for source, f in zip(("transit", "grid"), run["feedback"], strict=True):
            self.assertEqual(f["view"], digest(encode(review(source, 2))))
        self.assertEqual(
            [f["reason"] for f in run["feedback"]], ["lineage", "ambiguous"]
        )
        self.assertEqual(run["model"]["active"], "cascade")
        for key in ("linear", "neural"):
            self.assertEqual(run["residual"]["summary"][key]["status"], "rejected")
        self.assertIn("lookup 62", transcript(run))

    def test_damaged_report_keeps_deterministic_demo(self):
        with patch(
            "seriesweave.lifecycle.residual_evidence", side_effect=Fault("integrity")
        ):
            run = demonstrate()
        self.assertIsNone(run["residual"])
        self.assertIn("unavailable", transcript(run))
        self.assertEqual(run["model"]["active"], "cascade")
