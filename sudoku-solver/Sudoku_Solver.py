"""Sudoku solver using recursive backtracking.

Author: Raz Abasdid
"""

EMPTY = 0


def is_valid(board, row, col, num):
    """Return True if `num` can be placed at (row, col) without breaking the rules."""
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False

    box_row = 3 * (row // 3)
    box_col = 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[box_row + i][box_col + j] == num:
                return False

    return True


def find_empty(board):
    """Return the (row, col) of the next empty cell, or None if the board is full."""
    for row in range(9):
        for col in range(9):
            if board[row][col] == EMPTY:
                return row, col
    return None


def solve(board):
    """Solve the board in place. Return True if a solution was found."""
    cell = find_empty(board)
    if cell is None:
        return True

    row, col = cell
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = EMPTY

    return False


def is_valid_puzzle(board):
    """Check that the board is 9x9, uses only 0-9, and has no conflicting givens."""
    if len(board) != 9 or any(len(row) != 9 for row in board):
        return False
    for row in range(9):
        for col in range(9):
            num = board[row][col]
            if not isinstance(num, int) or not 0 <= num <= 9:
                return False
            if num != EMPTY:
                board[row][col] = EMPTY
                ok = is_valid(board, row, col, num)
                board[row][col] = num
                if not ok:
                    return False
    return True


def print_board(board):
    """Print the board with 3x3 box separators."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("------+-------+------")
        cells = []
        for j in range(9):
            if j % 3 == 0 and j != 0:
                cells.append("|")
            cells.append(str(board[i][j]) if board[i][j] != EMPTY else ".")
        print(" ".join(cells))


if __name__ == "__main__":
    puzzle = [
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

    print("Puzzle:")
    print_board(puzzle)

    if not is_valid_puzzle(puzzle):
        print("\nInvalid puzzle.")
    elif solve(puzzle):
        print("\nSolution:")
        print_board(puzzle)
    else:
        print("\nNo solution exists.")
