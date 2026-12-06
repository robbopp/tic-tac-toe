# Tic-Tac-Toe

A two-player tic-tac-toe game for the terminal, written in Python.

```
 X | O | X
---+---+---
   | O |
---+---+---
   | X |
```

## Run

Requires Python 3.

```bash
python3 main.py
```

## How to play

Players X and O take turns entering a position from 1 to 9:

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

The first player to get three in a row (horizontally, vertically or diagonally) wins. If the board fills up with no winner, it's a tie. Invalid or taken positions are rejected and the player is asked again.

## Files

- `main.py` – game loop and input handling
- `helpers.py` – board display, turn logic and win check
