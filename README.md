# Sudoku (CLI)

Fast, colorized terminal Sudoku game with multiple difficulties and a smart board generator. Displays an author badge and guides you through rules and gameplay.

## Features
- Optimized board generation using MRV heuristic for fast starts
- Difficulty: `Easy (15%)`, `Medium (30%)`, `Hard (60%)`, plus `demo`
- Color feedback: green for correct entries, red for incorrect
- Timer and score based on time, difficulty, and deletions
- Clear screen transitions for a clean UI
- Author label: by xzyqrn

## Requirements
- Python 3.8+
- A terminal that supports ANSI escape sequences (Windows PowerShell 7+ recommended)

## Run
```bash
python Sudoku.py
```
If `python` is not mapped, use:
```bash
py -3 Sudoku.py
```

## How to Play
- At start, choose a difficulty: `easy`, `medium`, `hard`, or `demo`
- Input moves as prompted:
  - Row: `1-9`
  - Column: `a-i`
  - Number: `1-9`
- Delete an entry: enter `0` as the number
- Exit anytime: type `exit`

## Scoring
- Score decreases with time and number of deletions
- Harder difficulties weigh time differently

## Notes
- The game uses ANSI colors; if colors do not show, try a modern terminal
- The module exposes `generate_board()` for programmatic use

## Author
- by xzyqrn
- My first game I built mostly on my own with very little AI assistance.
