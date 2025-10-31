import asyncio
import sys
from typing import Any

# python -m pip install google-genai
from google import genai

# Conditional function as Windows/Mac has different imports
if sys.platform == "win32":
    import msvcrt 
    async def wait_keypress() -> str:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, msvcrt.getch)
else:
    import termios, tty
    async def wait_keypress() -> str:
        # event loop
        loop = asyncio.get_running_loop()
        # file descriptor: int referring to open file or IO stream
        file_descriptor: int = sys.stdin.fileno()
        # original config to be used in the finally block
        old_config: list[Any] = termios.tcgetattr(file_descriptor)
        try:
            tty.setraw(file_descriptor)
            return await loop.run_in_executor(None, sys.stdin.read, 1)
        finally:
            termios.tcsetattr(file_descriptor, termios.TCSADRAIN, old_config)


def ask_gemini(matrix2048: list[list[int|None]]) -> str:
    """
    Note: this takes really long if free tier
    Note2: don't upload your api keys to github or anywhere online

    Remember to set the GEMINI_API_KEY environment variable

    Example output: 
    ```
    | 2  | 32 | 32 | 8  |
    | 16 | 8  | 16 | -  |
    | 32 | -  | 4  | -  |
    | -  | -  | -  | -  |

    Enter 'h' to prompt gemini, 'q' to quit
    Enter move (up=W, left=A, down=S, right=D) >>> 
    prompting Gemini


    Move Right to merge the 32s into a 64 and consolidate tiles towards one side.
    ```
    """
    GEMINI_CLIENT = "gemini-2.5-flash"
    print("prompting Gemini")
    try:
        client = genai.Client()
        response = client.models.generate_content(
            model=GEMINI_CLIENT, 
            contents=f"Am playing 2048 game. Matrix: {matrix2048}. What best move? One sentence answer."
        )
        return f"\n\n{response.text}\n\n"
    except Exception as e:
        return f"Failed to ask Gemini: {e}"
