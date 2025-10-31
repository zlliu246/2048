import unittest

from src.board import Board, Direction

class BoardTest(unittest.TestCase):

    def test_get_empty_coordinates(self) -> None:
        board = Board()
        board._matrix = [
            [2, 4, None, 4],
            [4, 16, 8, 16],
            [8, None, 4, None],
            [None, 1024, None, None],
        ]
        empty_coordinates = board._get_empty_coordinates()
        self.assertEqual(
            empty_coordinates, 
            [(0, 2), (2, 1), (2, 3), (3, 0), (3, 2), (3, 3)]
        )

    def test_is_full(self) -> None:
        board = Board()
        board._matrix = [
            [2, 4, None, 4],
            [4, 16, 8, 16],
            [8, None, 4, None],
            [None, 1024, None, None],
        ]
        self.assertFalse(board._is_full())

        board = Board()
        board._matrix = [
            [2, 4, 16, 4],
            [4, 16, 8, 16],
            [8, 2, 4, 2],
            [2, 1024, 8, 4],
        ]
        self.assertTrue(board._is_full())

    def test_get_matrix_coordinates(self) -> None:
        board = Board()
        self.assertEqual(
            board._get_matrix_coordinates(Direction.LEFT),
            [
                [(0, 0), (0, 1), (0, 2), (0, 3)], 
                [(1, 0), (1, 1), (1, 2), (1, 3)], 
                [(2, 0), (2, 1), (2, 2), (2, 3)], 
                [(3, 0), (3, 1), (3, 2), (3, 3)]
            ]
        )
        self.assertEqual(
            board._get_matrix_coordinates(Direction.RIGHT),
            [
                [(0, 3), (0, 2), (0, 1), (0, 0)], 
                [(1, 3), (1, 2), (1, 1), (1, 0)], 
                [(2, 3), (2, 2), (2, 1), (2, 0)], 
                [(3, 3), (3, 2), (3, 1), (3, 0)]
            ]
        )
        self.assertEqual(
            board._get_matrix_coordinates(Direction.UP),
            [
                [(0, 0), (1, 0), (2, 0), (3, 0)],
                [(0, 1), (1, 1), (2, 1), (3, 1)], 
                [(0, 2), (1, 2), (2, 2), (3, 2)], 
                [(0, 3), (1, 3), (2, 3), (3, 3)]
            ]
        )
        self.assertEqual(
            board._get_matrix_coordinates(Direction.DOWN),
            [
                [(3, 0), (2, 0), (1, 0), (0, 0)], 
                [(3, 1), (2, 1), (1, 1), (0, 1)], 
                [(3, 2), (2, 2), (1, 2), (0, 2)], 
                [(3, 3), (2, 3), (1, 3), (0, 3)]
            ]
        )

    def test_move_left_1(self) -> None:
        board = Board()
        board._matrix = [
            [None, 8, 2, 2],
            [4, 2, None, 2],
            [None, None, None, None],
            [None, None, None, 2]
        ]
        board.move(Direction.LEFT)
        self.assertEqual(
            board._matrix,
            [
                [8, 4, None, None],
                [4, 4, None, None],
                [None, None, None, None],
                [2, None, None, None],
            ]
        )

    def test_move_right_1(self) -> None:
        board = Board()
        board._matrix = [
            [None, 8, 2, 2],
            [4, 2, None, 2],
            [None, None, None, None],
            [None, None, None, 2]
        ]
        board.move(Direction.RIGHT)
        self.assertEqual(
            board._matrix,
            [
                [None, None, 8, 4],
                [None, None, 4, 4],
                [None, None, None, None],
                [None, None, None, 2],
            ]
        )

    def test_move_up_1(self) -> None:
        board = Board()
        board._matrix = [
            [None, 8, 2, 2],
            [4, 2, None, 2],
            [None, None, None, None],
            [None, None, None, 2]
        ]
        board.move(Direction.UP)
        self.assertEqual(
            board._matrix,
            [
                [4, 8, 2, 4],
                [None, 2, None, 2],
                [None, None, None, None],
                [None, None, None, None],
            ]
        )
   
    def test_move_down_1(self) -> None:
        board = Board()
        board._matrix = [
            [None, 8, 2, 2],
            [4, 2, None, 2],
            [None, None, None, None],
            [None, None, None, 2]
        ]
        board.move(Direction.DOWN)
        self.assertEqual(
            board._matrix,
            [
                [None, None, None, None],
                [None, None, None, None],   
                [None, 8, None, 2],
                [4, 2, 2, 4],
            ]
        )

    def test_merge_row(self) -> None:
        self.assertEqual(
            Board._merge_row([None, None, None, None]),
            [None, None, None, None]
        )
        self.assertEqual(
            Board._merge_row([8, None, None, None]),
            [8, None, None, None]
        )
        self.assertEqual(
            Board._merge_row([4, 4, None, None]),
            [8, None, None, None]
        )
        self.assertEqual(
            Board._merge_row([4, 2, 2, None]),
            [4, 4, None, None]
        )
        self.assertEqual(
            Board._merge_row([4, 2, 2, 4]),
            [4, 4, 4, None]
        )
        self.assertEqual(
            Board._merge_row([2, 2, 4, None]),
            [4, 4, None, None]
        )
        self.assertEqual(
            Board._merge_row([2, 8, 4, 16]),
            [2, 8, 4, 16]
        )

    def test_is_valid_move_1(self) -> None:
        board = Board()
        board._matrix = [
            [None, None, None, 2],
            [None, None, None, 4],
            [None, None, 4, 8],
            [2, 4, 8, 16],
        ]
        self.assertTrue(board.is_valid_move(Direction.LEFT))
        self.assertTrue(board.is_valid_move(Direction.UP))
        self.assertFalse(board.is_valid_move(Direction.RIGHT))
        self.assertFalse(board.is_valid_move(Direction.DOWN))

    def test_is_valid_move_1(self) -> None:
        board = Board()
        board._matrix = [
            [2, 8, 4, 2],
            [2, 4, 8, 16],
            [16, 8, 4, 2],
            [2, 4, 8, 16],
        ]
        self.assertTrue(board.is_valid_move(Direction.UP))
        self.assertTrue(board.is_valid_move(Direction.DOWN))
        self.assertFalse(board.is_valid_move(Direction.RIGHT))
        self.assertFalse(board.is_valid_move(Direction.LEFT))
        
    def test_is_win(self) -> None:
        board = Board()
        board._matrix = [
            [2, 8, 4, 2],
            [2, 4, 8, 16],
            [16, 8, 4, 2],
            [2, 4, 8, 16],
        ]
        self.assertFalse(board.is_win())

        board._matrix = [
            [2, 8, 4, 2],
            [2, 4, 8, 16],
            [16, 8, 2048, 2],
            [2, 4, 8, 2],
        ]
        self.assertTrue(board.is_win())

    def test_is_lose(self) -> None:
        board = Board()
        board._matrix = [
            [2, 8, 4, 2],
            [2, 4, 8, 16],
            [16, 8, 4, 2],
            [2, 4, 8, 16],
        ]
        self.assertFalse(board.is_lose())

        board._matrix = [
            [128, 8, 4, None],
            [2, 4, 8, 16],
            [16, 8, 4, 2],
            [2, 4, 8, 16],
        ]
        self.assertFalse(board.is_lose())

        board._matrix = [
            [128, 8, 4, 2],
            [2, 4, 8, 16],
            [16, 8, 4, 2],
            [2, 4, 8, 16],
        ]
        self.assertTrue(board.is_lose())


if __name__ == "__main__":
    unittest.main()

"""
To auto discover tests:

python3 -m unittest discover
"""