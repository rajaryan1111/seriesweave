import unittest
from dataclasses import replace

from seriesweave.annotation import Coordinate, annotate, axes
from seriesweave.intake import Fault


class AnnotationTests(unittest.TestCase):
    def test_outcomes(self):
        x = Coordinate("test", "Q", "XX", "unit", "SCA", "2017-Q1")
        other = replace(x, quarter="2017-Q2")
        self.assertEqual(annotate((x, other), (other, x))["unique"], 2)
        for attr in ("dataset", "frequency", "geo", "unit", "adjustment", "quarter"):
            self.assertEqual(
                annotate((x,), (replace(x, **{attr: "other"}),))["unmatched"], 1
            )
        with self.assertRaises(Fault):
            annotate((x, x), (x,))
        with self.assertRaises(Fault):
            annotate((x,), (x, x))

    def test_invalid_evidence(self):
        with self.assertRaises(Fault):
            axes(b'{"rows":[]}')
