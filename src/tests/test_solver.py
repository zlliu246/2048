import unittest 

from src.solver import Solver
from src.board import Board, Direction

class SolverTest(unittest.TestCase):

    def test_euclidean_dist(self) -> None:
        self.assertEqual(0, Solver._euclidean_dist((0, 0), (0, 0)))
        self.assertEqual(1, Solver._euclidean_dist((1, 0), (2, 0)))
        self.assertEqual(5, Solver._euclidean_dist((1, 4), (5, 1)))

    def test_get_best_move_1(self) -> None:
        board = Board()
        board._matrix = [
            [None, None, None, 4],
            [None, None, None, 4],
            [None, 16, 16, 4],
            [32, 16, 128, 128],
        ]
        solver = Solver(board)
        self.assertEqual(solver.guess_best_move(), Direction.RIGHT)

    def test_get_best_move_2(self) -> None:
        board = Board()
        board._matrix = [
            [None, None, None, 4],
            [None, None, None, 4],
            [None, 16, 16, 4],
            [32, 16, 128, 256],
        ]
        solver = Solver(board)
        self.assertEqual(solver.guess_best_move(), Direction.DOWN)

    def test_get_best_move_3(self) -> None:
        board = Board()
        board._matrix = [
            [32, 16, 2, 32],
            [None, 16, 16, 32],
            [None, None, None, 16],
            [None, None, None, 4],
        ]
        solver = Solver(board)
        self.assertEqual(solver.guess_best_move(), Direction.UP)

    def test_get_best_move_3(self) -> None:
        board = Board()
        board._matrix = [
            [64, 64, 2, 32],
            [None, 16, 16, 32],
            [None, None, None, 16],
            [None, None, None, 4],
        ]
        solver = Solver(board)
        self.assertEqual(solver.guess_best_move(), Direction.LEFT)


"""
To auto discover tests:

python3 -m unittest discover
"""