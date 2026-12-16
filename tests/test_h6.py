import unittest

from seriesweave.annotation import Coordinate
from seriesweave.controls import verify_optimizer
from seriesweave.intake import Fault


class OptimizerGate(unittest.TestCase):
    def test_reverse(self):
        keys = tuple(
            Coordinate("fixture", "Q", "XX", "demo", "test", str(i)) for i in range(22)
        )
        evidence = verify_optimizer(keys, keys[::-1])
        self.assertEqual(evidence["oracle_blocks"], 3)
        self.assertEqual(evidence["deletions"], 22)
        self.assertEqual(evidence["held_after_one_loss"], 1)
        self.assertFalse(evidence["learned_enabled"])

    def test_drift(self):
        with self.assertRaises(Fault):
            verify_optimizer((), ())
