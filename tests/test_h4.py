import unittest
from dataclasses import replace

from seriesweave.annotation import Coordinate
from seriesweave.controls import admissible, lexical_channels, outcome


class ControlTests(unittest.TestCase):
    def test_ties_and_wrong(self):
        self.assertEqual(outcome([[1, 1], [1, 1]], (1, 0))["ambiguous"], 2)
        self.assertEqual(outcome([[0, 9], [9, 0]], (1, 0))["correct"], 2)
        self.assertEqual(outcome([[0, 9], [9, 0]], (0, 1))["wrong"], 2)
        self.assertEqual(outcome([[0, 0], [0, 0]], (0, 1))["held"], 2)

    def test_lexical(self):
        same = lexical_channels("chain linked volumes", "chain linked volumes", 3)
        for k in ("lexical", "trigrams", "tokens", "tfidf"):
            self.assertEqual(same[k], 10000)
        self.assertEqual(same["frequency"], 3333)
        diff = lexical_channels("seasonally adjusted", "current prices", 3)
        self.assertEqual(diff["tfidf"], 0)
        self.assertEqual(diff["frequency"], 0)

    def test_no_incompatible_coordinate(self):
        a = Coordinate("sample", "Q", "XX", "demo", "seasonal", "2030-Q3")
        self.assertTrue(admissible(a, a))
        for key in ("geo", "frequency", "quarter", "dataset", "unit", "adjustment"):
            self.assertFalse(admissible(a, replace(a, **{key: "changed"})))
