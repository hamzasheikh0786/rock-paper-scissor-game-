# Rock Paper Scissors (CLI)

A simple command-line Rock-Paper-Scissors game written in Python. You play one round against the computer, and the program tells you what each side chose and who won.

## Requirements

- Python 3.6 or newer (uses f-strings)
- No external libraries (only the built-in `random` module)

## How to run

1. Save the code as `main.py`.
2. Open a terminal in the same folder.
3. Run:

   ```bash
   python main.py
   ```

   If that doesn't work, try `python3 main.py` (or `py main.py` on Windows).

## How to play

When prompted, type one letter and press Enter:

| Input | Choice   |
|-------|----------|
| `r`   | Rock     |
| `p`   | Paper    |
| `s`   | Scissors |

### Example

```
Enter your choice : p
You chose paper and computer chose rock
you win
```

## Rules

- Paper beats Rock
- Rock beats Scissors
- Scissors beats Paper
- Same choice on both sides is a tie

## How it works

- Each move is stored as a number: Rock = `1`, Paper = `-1`, Scissors = `0`.
- The computer picks a random number from `[1, -1, 0]` using `random.choice()`.
- Your letter is converted to a number with a lookup dictionary, and a second dictionary converts numbers back to words for printing.
- The program compares the two numbers to decide between tie, win, and lose.

## Known limitations

- Only lowercase `r`, `p`, or `s` are accepted. Any other input (including uppercase letters or full words) causes a `KeyError` crash.
- The game plays a single round and then exits.

## Ideas for improvement

- Validate input with `.get()` and accept uppercase letters using `.lower().strip()`.
- Add a loop so the player can play multiple rounds and keep a score.
- Rename the `dict` variable (it shadows Python's built-in `dict`).

## Author

Hamza Sheikh
