import unittest
from dataclasses import replace

from seriesweave import residual as r
from seriesweave.intake import Fault


class ResidualTests(unittest.TestCase):
    def test_disjoint_and_pinned(self):
        data = r.panels()
        self.assertEqual([len(d) for d in r.split(data).values()], [16, 16, 8, 8, 16])
        with self.assertRaises(Fault):
            r.split(data[:-1] + [data[0]])
        with self.assertRaises(Fault):
            r.split(data[:-1] + [replace(data[-1], truth={})])

    def test_no_truth_as_feature(self):
        data = r.panels()
        aliases = r.dictionary(data[:16])
        g = data[16]
        self.assertEqual(r.design(g, aliases), r.design(replace(g, truth={}), aliases))

    def test_mask_and_reservation(self):
        data = r.panels()
        aliases = r.dictionary(data[:16])
        for g in data[16:32]:
            fixed, edges = r.design(g, aliases)
            self.assertTrue(fixed)
            self.assertTrue(
                all(
                    i not in fixed
                    and j not in fixed.values()
                    and g.right[j].unit == "items"
                    for i, j in edges
                )
            )
            self.assertTrue(
                all(0 <= v <= 1 for features in edges.values() for v in features)
            )

    def test_prospective_replay_and_changed_policy(self):
        from seriesweave.qualification import digest, encode, evaluate, prepare

        plan = prepare()
        pin = "714435c59d13fc1c4963c2f54248389404529f8b2b87b6b9af469cfd13b9ef1f"
        result = evaluate(plan, pin)
        self.assertEqual(
            digest(encode(result)),
            "0c2fd792f56935284d644435fbb497f90cca431dce089e559493f75065bd0702",
        )
        self.assertEqual(result["decision"], "rejected")
        plan["arms"]["linear"]["cut"] = 1
        with self.assertRaises(Fault):
            evaluate(plan, pin)

    def test_collision_tie_bad_score_and_veto(self):
        from seriesweave.qualification import decisions, matrix, queries

        data = r.panels()
        q = queries([data[18]], r.dictionary(data[:16]))[0]
        self.assertEqual(decisions(q, matrix(q, lambda x: 1.0, 0)), q.fixed)
        with self.assertRaises(Fault):
            matrix(q, lambda x: float("nan"), 0)
        weights = matrix(q, lambda x: 0.0, 0)
        weights[0][next(j for j, b in enumerate(q.group.right) if b.unit == "kg")] = 1
        with self.assertRaises(Fault):
            decisions(q, weights)
