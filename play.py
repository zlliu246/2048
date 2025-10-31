import asyncio

from src.game import cli_game

# if False, players need to hit a key, and then Enter
# if True, players simply need to hit the key, without hitting Enter
IS_RESPONSIVE = True

asyncio.run(
    cli_game(
        is_responsive=IS_RESPONSIVE
    )
)

