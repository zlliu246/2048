
from typing import Sequence

from src.board import Board, Direction
from src.solver import Solver
from src.utils import wait_keypress, ask_gemini

async def cli_game(
    num_rows: int = 4,
    num_cols: int = 4,
    fill_choices: Sequence[int] = (2, 4),
    is_responsive: bool = True,
) -> None:
    """
    Basic 2048 game based on input()
    Players need to key in W, A, S or D, and hit enter to register moves
    """
    board = Board(num_rows, num_cols, fill_choices)
    solver = Solver(board)
    board.display()

    choice_to_dir_map = {
        "w": Direction.UP,
        "a": Direction.LEFT,
        "s": Direction.DOWN,
        "d": Direction.RIGHT,
    }

    while not (board.is_win() or board.is_lose()):
        choice = ""
        while choice not in {*choice_to_dir_map, "h", "l", "g"}:
            print("Use G to prompt gemini, L to leave game, H to execute locally guessed best move.")
            if is_responsive:
                print("Hit key to move (W=up, A=left, S=down, D=right) >>> ")
                choice = (await wait_keypress()).lower()
            else:
                choice = input("Type then hit Enter to move (W=up, A=left, S=down, D=right) >>> ").lower()
        
        if choice == "l":
            print("You have left the game")
            return

        if choice == "g":
            print(ask_gemini(board._matrix))
            continue

        if choice == "h":
            direction = solver.guess_best_move()
            print(f"Guessed best move: {direction.name}")
        else:
            direction = choice_to_dir_map[choice.lower()]

        if not board.is_valid_move(direction):
            print(f"{direction} is an invalid move. try again.")
            continue

        board.move(direction)
        board.random_fill()
        board.display()

    if board.is_win():
        print("winner")
    else:
        print("loser")


def simulate_2048(
    num_rows: int = 4,
    num_cols: int = 4,
    fill_choices: Sequence[int] = (2, 4),
    sleep_duration_seconds: float = 0.05,
    probability_of_random_move: float = 0.02,
) -> None:
    board = Board(num_rows, num_cols, fill_choices)
    solver = Solver(board)
    solver.simulate(
        sleep_duration_seconds = sleep_duration_seconds,
        probability_of_random_move = probability_of_random_move,
    )