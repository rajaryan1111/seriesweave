import unittest

from seriesweave.controls import eligibility
from seriesweave.intake import Fault


class EligibilityTests(unittest.TestCase):
    def test_no_training_from_controls(self):
        r = eligibility(
            {
                "controls": {
                    "coordinate": {"n": 22, "correct": 22, "held": 0, "wrong": 0}
                }
            }
        )
        self.assertFalse(r["fit_allowed"])
        self.assertEqual(r["headroom"], 0)
        self.assertEqual(r["qualified_models"], [])
        with self.assertRaises(Fault):
            eligibility(
                {
                    "controls": {
                        "coordinate": {"n": 22, "correct": 20, "held": 0, "wrong": 0}
                    }
                }
            )

    def test_holds_do_not_grant_training(self):
        r = eligibility(
            {
                "controls": {
                    "coordinate": {"n": 22, "correct": 20, "held": 2, "wrong": 0}
                }
            }
        )
        self.assertFalse(r["fit_allowed"])
        self.assertIn("no_semantic_labels", r["blocks"])
