import unittest
from random import Random

from seriesweave.intake import Fault
from seriesweave.match import assign
from seriesweave.solver import sensitivity, solve, sparse


class SolverTests(unittest.TestCase):
    def test_reference(self):
        rng = Random(214)
        for n in range(9):
            for m in range(9):
                for _ in range(6):
                    matrix = [[rng.randint(-2, 4) for j in range(m)] for i in range(n)]
                    self.assertEqual(solve(matrix), assign(matrix), matrix)

    def test_ties_and_gap(self):
        self.assertEqual(solve([[2, 2], [2, 2]]), (4, ((0, 1), (0, 1))))
        self.assertEqual(solve([[3], [3]]), (3, ((-1, 0), (-1, 0))))
        self.assertEqual(
            sensitivity([[9, 8], [8, 0]], 0),
            {"target": 1, "local_gap": -1, "global_gap": 7},
        )
        self.assertEqual(solve([[9, 1], [8, 0]])[1][0], (0, 1))

    def test_limits(self):
        self.assertEqual(sparse(200, 200, [(i, i, 2) for i in range(200)])[0], 400)
        self.assertEqual(
            solve([[1] * 200 for _ in range(200)])[1][0], tuple(range(200))
        )
        for edges in ([(0, 1, 1)], [(0, 0, 1), (0, 0, 2)], [(0, 0, False)]):
            with self.assertRaises(Fault):
                sparse(1, 1, edges)
        for matrix in ([[True]], [[1], []], [[0] * 201]):
            with self.assertRaises(Fault):
                solve(matrix)
