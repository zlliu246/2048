import random
import time
from copy import deepcopy

from src.board import Board, Direction, Coordinate

class Solver:
    """
    Class containing functionality to attempt to solve the 2048 game
    """

    def __init__(self, board: Board) -> None:
        self._board = board
        self._num_rows = board._num_rows
        self._num_cols = board._num_cols

    def guess_best_move(self) -> Direction:
        """
        2 scores are calculated for each valid move
            - corner_score: heuristic score that rewards largest tile being in a corner
            - merge_score: total sum of merges if move goes through
        
        best move selected based on (corner score, merge score)
        """
        valid_directions = [
            direction for direction in Direction 
            if self._board.is_valid_move(direction)
        ]

        best_direction = None
        best_scores = [float("-inf"), float("-inf")]
        for direction in valid_directions:
            scores = [
                self._get_corner_score(direction),
                self._get_merge_score(direction),
            ]
            if scores > best_scores:
                best_scores = scores
                best_direction = direction
        return best_direction

    def _get_merge_score(self, direction: Direction) -> float:
        """
        merge score = total sum of merges resulting from move
        """
        if direction in [Direction.LEFT, Direction.RIGHT]:
            rows = self._board._matrix
        else:
            rows = [
                [
                    self._board._matrix[row_i][col_i]
                    for row_i in range(self._num_rows)
                ] 
                for col_i in range(self._num_cols)
            ]
        merge_score = 0
        for row in rows:
            for i in range(len(row) - 1):
                if row[i] == row[i+1]:
                    merge_score += row[i] or 0
        return merge_score

    def _get_corner_score(self, direction: Direction) -> float:
        """
        corner score = heuristic for how far largest tiles are away from corner
        intuition: large tiles are better off at a corner as compared to in the middle
        """
        corner_coords = [
            (0, 0), 
            (0, self._num_cols-1), 
            (self._num_rows-1, 0), 
            (self._num_rows-1, self._num_cols-1),
        ]
        # simulate move but using a deepcopy
        testboard = Board()
        testboard._matrix = deepcopy(self._board._matrix)
        testboard.move(direction)
        
        # find largest cell
        largest_cell = max(cell for row in testboard._matrix for cell in row if cell)

        # find coordinates of largest cell
        coordinates_of_largest_cells = [
            (row_i, col_i)
            for row_i in range(self._num_rows)
            for col_i in range(self._num_cols)
            if testboard._matrix[row_i][col_i] == largest_cell
        ]

        # for each largest_cell, find min euclidean distance to corner
        dist_to_corner = float("inf")
        for coord in coordinates_of_largest_cells:
            for corner_coord in corner_coords:
                dist = self._euclidean_dist(coord, corner_coord)
                dist_to_corner = min(dist_to_corner, dist)
        return - dist_to_corner

    @staticmethod
    def _euclidean_dist(coord: Coordinate, corner_coord: Coordinate) -> float:
        row_i, col_i = coord
        row_j, col_j = corner_coord
        return ( (row_i - row_j)**2 + (col_i - col_j)**2 ) ** 0.5

    def simulate(
        self,
        sleep_duration_seconds: float = 0.05,
        probability_of_random_move: float = 0.02,
    ) -> None:
        """
        Run board.guess_best_move() repeatedly in attempt to solve 2048
        """
        board = self._board
        board.display()

        while (not board.is_win() and not board.is_lose()):
            if random.random() <= probability_of_random_move:
                valid_moves = [
                    direction for direction in Direction
                    if board.is_valid_move(direction)
                ]
                move: Direction = random.choice(valid_moves)
                print(f"Random move: {move.name}")
            else:
                move: Direction = self.guess_best_move()
                print(f"Guessed best move: {move.name}")
            board.move(move)
            board.random_fill()
            board.display()
            time.sleep(sleep_duration_seconds)

        if board.is_win():
            print("winner")
        else:
            print("loser")
