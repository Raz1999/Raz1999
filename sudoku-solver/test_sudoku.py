import copy
import unittest

from Sudoku_Solver import is_valid_puzzle, solve

PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def is_complete_solution(board):
    digits = set(range(1, 10))
    rows = all(set(r) == digits for r in board)
    cols = all({board[r][c] for r in range(9)} == digits for c in range(9))
    boxes = all(
        {board[br + i][bc + j] for i in range(3) for j in range(3)} == digits
        for br in (0, 3, 6)
        for bc in (0, 3, 6)
    )
    return rows and cols and boxes


class TestSudokuSolver(unittest.TestCase):
    def test_solves_classic_puzzle(self):
        board = copy.deepcopy(PUZZLE)
        self.assertTrue(solve(board))
        self.assertTrue(is_complete_solution(board))

    def test_keeps_given_digits(self):
        board = copy.deepcopy(PUZZLE)
        solve(board)
        for r in range(9):
            for c in range(9):
                if PUZZLE[r][c]:
                    self.assertEqual(board[r][c], PUZZLE[r][c])

    def test_empty_board_is_solvable(self):
        board = [[0] * 9 for _ in range(9)]
        self.assertTrue(solve(board))
        self.assertTrue(is_complete_solution(board))

    def test_rejects_conflicting_givens(self):
        board = copy.deepcopy(PUZZLE)
        board[0][2] = 5  # 5 already in row 0
        self.assertFalse(is_valid_puzzle(board))

    def test_rejects_column_conflict(self):
        board = copy.deepcopy(PUZZLE)
        board[2][0] = 5  # 5 already in column 0
        self.assertFalse(is_valid_puzzle(board))


if __name__ == "__main__":
    unittest.main()
