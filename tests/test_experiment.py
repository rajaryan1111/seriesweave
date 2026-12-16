import math
import unittest

from seriesweave.challenge import frozen
from seriesweave.diagnosis import diagnose
from seriesweave.experiment import assess, metrics, prepare, reliability
from seriesweave.learning import fit_logit


class Evaluation(unittest.TestCase):
    def test_numerical_reference(self):
        # Symmetric logistic pairs at two magnitudes have a monotone derivative.
        lo, hi = 0.0, 10.0
        for _ in range(70):
            mid = (lo + hi) / 2
            if mid > sum(2 * x / (1 + math.exp(mid * x)) for x in (1.0, 0.4)):
                hi = mid
            else:
                lo = mid
        b, w = fit_logit([((x,), int(x > 0)) for x in (1.0, -1.0, 0.4, -0.4)])
        self.assertAlmostEqual(b, 0)
        self.assertAlmostEqual(w, lo, places=6)

    def test_diagnosis(self):
        r = diagnose()
        self.assertEqual(r["exposed"]["maximum_bp"], 6928)
        self.assertLess(r["gradient_infinity"], 1e-7)

    def test_calibration(self):
        r = reliability([(0.0, 0), (1.0, 1), (0.5, 0), (0.5, 1)])
        self.assertEqual(r["brier"], 0.125)
        self.assertEqual(r["ece"], 0)
        self.assertEqual(metrics(0, 0, 5, 6)["precision"], None)
        self.assertEqual(metrics(2, 1, 5, 6)["f1"], 0.5)

    def test_selection(self):
        blocks = frozen()
        p = prepare()
        self.assertEqual(p, prepare())
        r = assess(blocks["select"], p["winner"], p)
        self.assertEqual(r["policy"]["n"], 48)
        self.assertEqual(len(r["ledger"]), 48)

    def test_frozen_disposition(self):
        from seriesweave.experiment import digest, encode, evaluate

        plan = prepare()
        r = evaluate(
            plan, "3fb186843c80aed5516e7a7faba9eb3cb1250e0fc85b384d47e5f04d2df0a120"
        )
        self.assertEqual(
            digest(encode(r)),
            "8fc50ec1840722e90a72c9f219615511abdf53a1a2c07fe43c758a97900f42fe",
        )
        self.assertFalse(r["eligible"])
        for item in r["reports"].values():
            self.assertEqual(len(item["ledger"]), 72)
