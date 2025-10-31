import random
from typing import NamedTuple, Sequence
from enum import Enum
from collections import deque
from copy import deepcopy

class Coordinate(NamedTuple):
    row_i: int
    col_i: int

class Direction(Enum):
    UP = 1
    DOWN = 2
    LEFT = 3
    RIGHT = 4

class Board:
    def __init__(
        self, 
        num_rows: int = 4,
        num_cols: int = 4,
        fill_choices: Sequence[int] = (2, 4),
    ) -> None:
        self._num_rows: int = num_rows
        self._num_cols: int = num_cols
        self._fill_choices: Sequence[int] = fill_choices
        self._matrix: list[list[int]] = [
            [None for __ in range(num_cols)] for _ in range(num_rows)
        ]
        self._random_fill_2()
        self._validate()

    def _validate(self) -> None:
        num_rows = self._num_rows
        num_cols = self._num_cols
        fill_choices = self._fill_choices

        if num_rows < 3:
            raise ValueError(f"num_rows cannot be less than 3, but is {num_rows}")
        if num_cols < 3:
            raise ValueError(f"num_cols cannot be less than 3, but is {num_cols}")

    def display(self) -> None:
        """
        Displays self._data in human-readable format
        """
        cell_width = -1
        for row in self._matrix:
            for val in row:
                val = str(val or "-")
                cell_width = max(cell_width, 2 + len(val))
        
        for row in self._matrix:
            display_row = []
            for val in row:
                val = str(val or "-")
                display_row.append(val.center(cell_width))
            print("|" + "|".join(display_row) + "|")
        print()

    def _get_empty_coordinates(self) -> list[Coordinate]:
        """
        Returns set of coordinates where cell is None
        """
        empty_coordinates: list[Coordinate] = []
        for row_i in range(self._num_rows):
            for col_i in range(self._num_cols):
                if self._matrix[row_i][col_i] is None:
                    empty_coordinates.append((row_i, col_i))
        return empty_coordinates
    
    def _is_full(self) -> bool:
        """
        Returns True if board is full, False if board is not full
        """
        return len(self._get_empty_coordinates()) == 0

    def _random_fill_2(self) -> None:
        """
        Randomly fill N empty cells with 2
        """
        for _ in range(random.randrange(2, 7)):
            empty_coordinates = self._get_empty_coordinates()
            row_i, col_i = random.choice(empty_coordinates)
            self._matrix[row_i][col_i] = 2

    def move(self, direction: Direction) -> None:
        """
        Actually move the coordinates as 2048 would move them
        """
        matrix_coordinates = self._get_matrix_coordinates(direction)
        for row_coordinates in matrix_coordinates:
            row_values = [self._matrix[row_i][col_i] for row_i, col_i in row_coordinates]
            new_values = self._merge_row(row_values)
            for i, (row_i, col_i) in enumerate(row_coordinates):
                self._matrix[row_i][col_i] = new_values[i]

    def _get_matrix_coordinates(self, direction: Direction) -> list[list[Coordinate]]:
        """
        Generate coordinates of rows based on direction. 
        
        eg. if LEFT, we want to process each row, starting from the left
        """
        if direction in [Direction.LEFT, Direction.RIGHT]:
            matrix_coordinates: list[list[Coordinate]] = []
            for row_i in range(self._num_rows):
                row_coordinates: list[Coordinate] = []
                for col_i in range(self._num_cols):
                    coordinate = (row_i, col_i)
                    row_coordinates.append(coordinate)
                if direction == Direction.RIGHT:
                    row_coordinates = row_coordinates[::-1]
                matrix_coordinates.append(row_coordinates)
            return matrix_coordinates

        elif direction in [Direction.UP, Direction.DOWN]:
            matrix_coordinates: list[list[Coordinate]] = []
            for col_i in range(self._num_cols):
                row_coordinates: list[Coordinate] = []
                for row_i in range(self._num_rows):
                    coordinate = (row_i, col_i)
                    row_coordinates.append(coordinate)
                if direction == Direction.DOWN:
                    row_coordinates = row_coordinates[::-1]
                matrix_coordinates.append(row_coordinates)
            return matrix_coordinates
        
    @staticmethod
    def _merge_row(row: Sequence[int|None]) -> list[int|None]:
        """
        Given row of values, merge numbers towards left
        eg. [2, 2, 4, None] becomes [4, 4, None, None]
        """
        original_length: int = len(row)
        new_row: list[int|None] = []
        dq = deque([n for n in row if n is not None])
        while len(dq) >= 2:
            left = dq.popleft()
            right = dq.popleft()
            if left != right:
                new_row.append(left)
                dq.appendleft(right)
            else:
                new_row.append(left * 2)
        new_row.extend(list(dq))
        return new_row + [None] * (original_length - len(new_row))

    def random_fill(self) -> None:
        """
        Randomly fills one empty cell with a number from _fill_choices
        """
        empty_coordinates = self._get_empty_coordinates()
        row_i, col_i = random.choice(empty_coordinates)
        self._matrix[row_i][col_i] = random.choice(self._fill_choices)
        
    def is_valid_move(self, direction: Direction) -> bool:
        """
        Valid move: if there are changes to _matrix
        """
        testboard = Board()
        testboard._matrix = deepcopy(self._matrix)
        testboard.move(direction)
        return testboard._matrix != self._matrix

    def is_win(self) -> bool:
        """
        Win if player manages to get a 2048
        """
        for row in self._matrix:
            for val in row:
                if val == 2048:
                    return True
        return False

    def is_lose(self) -> bool:
        """
        Lose if board is full, and player has no valid moves
        """
        def _gen_neighbours_coordinates(row_i, col_i):
            if row_i > 0:
                yield row_i - 1, col_i
            if col_i > 0:
                yield row_i ,col_i - 1
            if row_i < self._num_rows - 1:
                yield row_i + 1, col_i
            if col_i < self._num_cols - 1:
                yield row_i, col_i + 1
        
        for row_i in range(self._num_rows):
            for col_i in range(self._num_cols):
                value = self._matrix[row_i][col_i]
                if value is None:
                    return False
                for nb_row_i, nb_col_i in _gen_neighbours_coordinates(row_i, col_i):
                    if value == self._matrix[nb_row_i][nb_col_i]:
                        return False
        return True
