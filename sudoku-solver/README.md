# Sudoku Solver

Solves any standard 9×9 Sudoku puzzle using recursive backtracking.

## How it works

1. Find the next empty cell.
2. Try the digits 1–9, keeping only the ones that don't break the row, column or 3×3 box rules.
3. Recurse. If no digit leads to a solution, undo the move and backtrack.

Before solving, the program checks that the puzzle is valid: it must be 9×9, use only the digits 0–9, and have no conflicting givens.

## Usage

```bash
python3 Sudoku_Solver.py        # solves the example puzzle
python3 -m unittest test_sudoku # runs the tests
```

Use `0` for empty cells:

```python
from Sudoku_Solver import solve, print_board

board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    # ...
]
if solve(board):
    print_board(board)
```

Output:

```
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
...
```

Python 3, no external libraries.
