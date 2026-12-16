import unittest
from dataclasses import replace
from itertools import product
from random import Random

from seriesweave.intake import Fault
from seriesweave.match import Field, assign, conventional, normalize, reconcile


class AssignmentTests(unittest.TestCase):
    def test_greedy_fails_and_partial_tie(self):
        self.assertEqual(assign([[9, 8], [8, 0]]), (16, ((1,), (0,))))
        self.assertEqual(
            assign([[2, 2, 0], [2, 2, 0], [0, 0, 1]]), (5, ((0, 1), (0, 1), (2,)))
        )
        self.assertEqual(assign([[3], [3]]), (3, ((-1, 0), (-1, 0))))
        self.assertEqual(assign([[0, -1]]), (0, ((-1,),)))

    def test_independent_enumeration(self):
        rng = Random(51)
        for n, m in product(range(1, 5), repeat=2):
            for _ in range(8):
                weights = [[rng.randrange(-1, 5) for _ in range(m)] for _ in range(n)]
                plans = {}
                for p in product(range(-1, m), repeat=n):
                    chosen = [j for j in p if j >= 0]
                    if len(set(chosen)) != len(chosen):
                        continue
                    if all(j < 0 or weights[i][j] > 0 for i, j in enumerate(p)):
                        plans[p] = sum(weights[i][j] for i, j in enumerate(p) if j >= 0)
                best = max(plans.values())
                choices = tuple(
                    tuple(sorted({p[i] for p in plans if plans[p] == best}))
                    for i in range(n)
                )
                self.assertEqual(assign(weights), (best, choices))

    def test_limits(self):
        for w in ([[1] * 11], [[1]] * 11, [[1], [2, 3]], [[True]]):
            with self.assertRaises(Fault):
                assign(w)
        with self.assertRaises(Fault):
            assign([[1, 2]], budget=1)

    def test_veto_ties_abstention_and_order(self):
        a = Field("east", "East orders")
        b = Field("b", "east_orders")
        self.assertEqual(normalize(a.label), normalize(b.label))
        self.assertEqual(reconcile([a], [b], "path")[0].target, "b")
        for bad in (
            replace(b, unit="kg"),
            replace(b, period=""),
            replace(b, definition="returns"),
            replace(b, grain="year"),
        ):
            row = reconcile([a], [bad], "lexical")[0]
            self.assertEqual((row.status, row.target), ("hold", None))
        c = replace(b, key="c")
        self.assertEqual(reconcile([a], [b, c]), reconcile([a], [c, b]))
        self.assertEqual(reconcile([a], [b, c])[0].status, "ambiguous")
        self.assertEqual(reconcile([a], [])[0].status, "unmatched")
        self.assertEqual(
            reconcile([a], [replace(b, label="other")], "lexical")[0].status,
            "unmatched",
        )
        self.assertEqual(
            reconcile([a, replace(a, key="alt")], [b])[1].status, "ambiguous"
        )
        with self.assertRaises(Fault):
            reconcile([a, a], [b])
        with self.assertRaises(Fault):
            reconcile([replace(a, key="../x")], [b])

    def test_baseline_residual(self):
        for method in conventional:
            self.assertIsNone(
                reconcile(
                    [Field("q", "Purchases Eastern")],
                    [Field("x", "Orders Atlantic")],
                    method,
                )[0].target
            )

    def test_cascade_prioritizes_identity_over_identical_label(self):
        source = Field("q", "Current", identifier="k")
        choices = [Field("x", "Historic", identifier="k"), Field("y", "Current")]
        self.assertEqual(reconcile([source], choices)[0].target, "x")

    def test_rank_tie_and_score_veto(self):
        item = Field("s", "A")
        choices = [Field("x", "X"), Field("y", "Y")]
        self.assertEqual(
            reconcile([item], choices, scorer=lambda a, b: 1, rank_only=True)[0].status,
            "ambiguous",
        )
        with self.assertRaises(Fault):
            reconcile([item], choices, scorer=lambda a, b: 10001)
        rejected = replace(item, unit="kg")
        self.assertEqual(
            reconcile([rejected], choices, scorer=lambda a, b: 10001)[0].status, "hold"
        )
