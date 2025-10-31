# Environment setup

### Install required Python dependencies
```
pip install -r requirements.txt
```

Note: best practice to do this in a Python venv

### Set Gemini API key
Functionality to prompt Gemini API has been set up in one of the functions in utils.py
This requires that we 1) get a Gemini API key 2) set it to the GEMINI_API_KEY environment variable

MacOS/Linux
```
export GEMINI_API_KEY = {YOUR_GEMINI_API_KEY}
```

Windows
```
export GEMINI_API_KEY = {YOUR_GEMINI_API_KEY}
```

Note: treat your API keys like passwords, and do not upload them online anywhere

# Play 2048

```
python play.py
```

Sample output:
```
| - | - | 2 | - |
| - | - | - | 2 |
| - | - | - | - |
| - | - | - | 2 |

Use G to prompt gemini, L to leave game, H to execute locally guessed best move.
Hit key to move (W=up, A=left, S=down, D=right) >>> 
```
- to move up, hit W
- to move left, hit A
- to move down, hit S
- to hit right, hit D

- to leave the game, hit L
- to prompt Gemini, Hit G
    - note that this can only be done if you've set the GEMINI_API_KEY env variable to a valid API key
    - note: if your Gemini API key is in the free tier, this might take quite a while (~20 seconds)
- to make a guess for the best move, hit H
    - note: this algorithm is calculated locally in `solver.py`

# Run a simulation of 2048

```
python simulate.py
```

When run, 2048 will play on its own. Each move is determined by `solver.py`

# Running unit tests

Unit tests are housed in `src/tests`. 

To run all unit tests, run:
```
python3 -m unittest discover
```