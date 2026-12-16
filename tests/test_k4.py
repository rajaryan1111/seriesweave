import unittest
from random import Random

from seriesweave.flow import reconcile
from seriesweave.intake import Fault
from seriesweave.scale import decompose, workload


class ScaleTests(unittest.TestCase):
    def test_counterfactuals(self):
        rng = Random(4401)
        for _ in range(200):
            a = {x: rng.randint(1, 2) for x in "abcd"}
            b = {x: rng.randint(1, 2) for x in "abc"}
            w = {(x, y): rng.randint(-4, 7) for x in a for y in b if rng.randrange(3)}
            locks = frozenset(list(w)[: rng.randrange(2)])
            actual = decompose(a, b, w, locks)
            self.assertEqual(
                actual, decompose(bad_order(a), bad_order(b), bad_order(w), locks)
            )
            ref = reconcile(a, b, w, locks)
            self.assertEqual(actual.fit, ref)
            # Direct enumeration independent of the flow implementation.
            if len(w) > 8:
                continue
            feasible = []
            for mask in range(1 << len(w)):
                s = {e for i, e in enumerate(w) if mask >> i & 1}
                if locks <= s and all(
                    sum(e[k] == x for e in s) <= c
                    for k, side in enumerate((a, b))
                    for x, c in side.items()
                ):
                    feasible.append((sum(w[e] for e in s), s))
            self.assertEqual(actual.fit.value, max(v for v, _ in feasible))
            for e, loss in actual.fit.loss.items():
                flips = [v for v, s in feasible if (e in s) != (e in actual.fit.chosen)]
                self.assertEqual(loss, actual.fit.value - max(flips) if flips else None)

    def test_saturated_and_locked(self):
        rng = Random(1448)
        for n in range(2, 9):
            a = {str(i): rng.randint(1, 4) for i in range(n)}
            b = {str(i): rng.randint(1, 4) for i in range(n)}
            w = {(x, y): rng.choice([-10000, -5, 0, 1, 10000]) for x in a for y in b}
            locks = frozenset((x, x) for x in a if rng.randrange(2))
            self.assertEqual(decompose(a, b, w, locks).fit, reconcile(a, b, w, locks))

    def test_one_bridge_must_hold_both_blocks(self):
        a, b, w = workload(40, 40)
        w["19", "20"] = -10000
        got = decompose(a, b, w)
        self.assertEqual(got.held_components, 1)
        self.assertEqual(got.held, frozenset(w))
        self.assertFalse(got.fit.loss)

    def test_connected_hold(self):
        a = {str(i): 1 for i in range(25)}
        edges = {(x, "x"): 1 for x in a}
        edges["z", "z"] = 7
        got = decompose({**a, "z": 1, "free": 1}, {"x": 1, "z": 1}, edges)
        self.assertFalse(got.complete)
        self.assertEqual(got.fit.value, 7)
        self.assertEqual(len(got.held), 25)
        self.assertEqual(got.isolated_left, ("free",))
        self.assertEqual(set(got.fit.loss), {("z", "z")})
        with self.assertRaises(Fault):
            decompose(
                a,
                {"x": 1},
                {(x, "x"): 1 for x in a},
                frozenset({("1", "x"), ("2", "x")}),
            )

    def test_whole_block(self):
        a = {str(i): 1 for i in range(9)}
        edges = {(x, y): 100 for x in a for y in a}
        self.assertEqual(decompose(a, a, edges).held, frozenset(edges))
        edges.pop(("1", "1"))
        self.assertTrue(decompose(a, a, edges).complete)

    def test_catalogue(self):
        a, b, w = workload(615, 651)
        result = decompose(a, b, w)
        self.assertTrue(result.complete)
        self.assertEqual(len(result.fit.loss), len(w))
        self.assertEqual(len(result.isolated_right), 36)
        self.assertEqual(result.fit.value, 615 * 1000)
        self.assertEqual(len(result.fit.chosen), 615)

    def test_invalid(self):
        for a, b, w in [
            ({"a": 1}, {"a": 0}, {}),
            ({"x": 1}, {"x": 1}, {("x", "x"): False}),
            ({}, {}, {("x", "x"): 4}),
            ({str(i): 1 for i in range(2001)}, {}, {}),
        ]:
            with self.assertRaises(Fault):
                decompose(a, b, w)


def bad_order(d):
    return dict(reversed(d.items()))
