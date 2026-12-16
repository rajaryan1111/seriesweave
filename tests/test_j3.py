import unittest
from random import Random

from seriesweave.flow import reconcile
from seriesweave.intake import Fault


class FlowTests(unittest.TestCase):
    def test_enumeration(self):
        rng = Random(913)
        for _ in range(90):
            a = {x: rng.randint(1, 2) for x in "abc"}
            b = {x: rng.randint(1, 2) for x in "xy"}
            values = {
                (x, y): rng.randint(-2, 5) for x in a for y in b if rng.randrange(4)
            }
            edges = list(values)
            must = frozenset(edges[: rng.randrange(2)])
            feasible = []
            for i in range(1 << len(edges)):
                chosen = {e for j, e in enumerate(edges) if i >> j & 1}
                if must <= chosen and all(
                    sum(e[k] == v for e in chosen) <= c
                    for k, side in enumerate((a, b))
                    for v, c in side.items()
                ):
                    feasible.append((sum(values[e] for e in chosen), chosen))
            opt = max(s for s, _ in feasible)
            got = reconcile(a, b, values, must)
            self.assertIn((got.value, set(got.chosen)), feasible)
            self.assertEqual(got.value, opt)
            self.assertEqual(got, reconcile(a, b, dict(reversed(values.items())), must))
            for e in edges:
                opposite = [s for s, t in feasible if (e in t) != (e in got.chosen)]
                self.assertEqual(got.loss[e], opt - max(opposite) if opposite else None)

    def test_conflicts_and_limits(self):
        v = {("a", "x"): 3, ("a", "y"): 4}
        for a, b, w, m in [
            ({"a": 1}, {"x": 1, "y": 1}, v, frozenset(v)),
            ({"a": 1}, {"x": 1}, v, frozenset()),
            ({"a": True}, {}, {}, frozenset()),
            ({str(i): 1 for i in range(25)}, {}, {}, frozenset()),
            ({}, {}, {}, frozenset(v)),
        ]:
            with self.assertRaises(Fault):
                reconcile(a, b, w, m)

    def test_reroute_and_tie(self):
        z = {"a": 1, "b": 1}
        v = {("a", "a"): 6, ("b", "a"): 4, ("a", "b"): 4}
        self.assertEqual(reconcile(z, z, v).value, 8)
        v["a", "a"] = 8
        self.assertEqual(set(reconcile(z, z, v).loss.values()), {0})
        self.assertFalse(reconcile(z, {}, {}).chosen)
