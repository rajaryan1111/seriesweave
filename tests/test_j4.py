import unittest

from seriesweave.classify import Node, compare_controls, fixture, inventory, scores
from seriesweave.intake import Fault


class ClassificationTests(unittest.TestCase):
    def test_tree(self):
        for group in [
            (Node("a", "foo", "b"), Node("b", "foo", "a")),
            (Node("a", "foo", "z"),),
            (Node("a", "a", ""),) * 2,
            (Node("a", "x" * 97, ""),),
            (Node("a", "!!!", ""),),
        ]:
            with self.assertRaises(Fault):
                inventory(group)

    def test_order_and_mask(self):
        old, new = fixture()
        self.assertEqual(scores(old, new), scores(old[::-1], new[::-1]))
        self.assertNotIn(("01", "30"), scores(old, new))
        self.assertEqual(scores(old, new)["04", "04"]["title"], 10000)

    def test_controls(self):
        c = compare_controls()
        self.assertEqual(len(c), 7)
        self.assertEqual(c["blend"]["ties"], 2)
        self.assertGreaterEqual(c["blend"]["hits"], 5)
        self.assertGreater(c["blend"]["hits"], c["code"]["hits"])
        self.assertEqual(c["blend"]["miss"], 0)
