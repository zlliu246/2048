from src.game import simulate_2048

# sleep duration between each iteration, in seconds
SLEEP_DURATION_SECONDS = 0.05

# probability of the move being a random one instead of
# the move calculated in solver.py
PROBABILITY_OF_RANDOM_MOVE = 0.01

simulate_2048(
    sleep_duration_seconds = SLEEP_DURATION_SECONDS,
    probability_of_random_move = PROBABILITY_OF_RANDOM_MOVE,
)
