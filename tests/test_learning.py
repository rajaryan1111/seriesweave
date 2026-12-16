import json
import math
import unittest
from dataclasses import replace

from seriesweave.intake import Fault, digest
from seriesweave.learning import (
    assess,
    decide,
    fit_logit,
    groups,
    load,
    run,
    train,
    validate,
)
from seriesweave.match import reconcile


class LearningTests(unittest.TestCase):
    def test_analytic_intercept_and_symmetric_slope(self):
        b, w = fit_logit([((0.0,), 1)] * 3 + [((0.0,), 0)])
        self.assertAlmostEqual(b, math.log(3), places=6)
        self.assertAlmostEqual(w, 0)
        b, w = fit_logit([((-1.0,), 0), ((1.0,), 1)])
        self.assertAlmostEqual(b, 0)
        self.assertAlmostEqual(w, 2 / (1 + math.exp(w)), places=6)
        with self.assertRaises(Fault):
            fit_logit([((1.0,), 1)])

    def test_leakage_guards(self):
        g = groups()
        validate(g)
        for key in ("publisher", "layout", "period", "entities"):
            with self.assertRaises(Fault):
                validate(g[:-1] + [replace(g[-1], **{key: getattr(g[0], key)})])
        with self.assertRaises(Fault):
            train(g[10:22])

    def test_artifact(self):
        g = groups()
        m = train(g[:12])
        data = m.dump()
        self.assertEqual(load(data, digest(data), m.training).dump(), data)
        for raw in (data + b"x", b"x" * 1000001, b"{}", b"[]"):
            with self.assertRaises(Fault):
                load(raw, digest(data), m.training)
        for field, bad in (
            ("version", 2),
            ("weights", [float("nan")] * 8),
            ("idf", {}),
            ("weights", [1e20] * 8),
        ):
            value = json.loads(data)
            value[field] = bad
            blob = json.dumps(value).encode()
            with self.assertRaises(Fault):
                load(blob, digest(blob), m.training)
        with self.assertRaises(Fault):
            load(data, digest(data), "0" * 64)
        case = g[12]
        self.assertEqual(
            decide(case, "learned", 7000, m, withdrawn=True),
            reconcile(case.left, case.right),
        )
        with self.assertRaises(Fault):
            decide(case, "learned", 7000, None)
        bad = replace(case, left=(replace(case.left[0], unit="kg"),))
        self.assertEqual(decide(bad, "learned", 7000, m)[0].status, "hold")

    def test_repeatable_ledger(self):
        a = run()
        self.assertEqual(a, run())
        for row in a["metrics"].values():
            self.assertEqual(row["n"], 48)
            self.assertEqual(row["matchable"], 40)
            self.assertEqual(row["correct"] + row["wrong"] + row["holds"], 48)
        self.assertEqual(a["default"], "cascade")
        self.assertEqual(len(a["ledger"]["learned"]), 48)

    def test_metrics_empty_acceptance(self):
        row = assess(groups()[:1], "lexical", 10000, None)[0]
        self.assertEqual(row["coverage"], 0)
        self.assertIsNone(row["precision"])
