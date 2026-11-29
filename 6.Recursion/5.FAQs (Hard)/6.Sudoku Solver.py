"""
Sudoku Solver

Create a program that fills in the blank cells in a Sudoku puzzle to solve it.

Every sudoku solution needs to follow to these guidelines:

1) In every row, the numbers 1 through 9 must appear exactly once.

2) In every column, the numbers 1 through 9 must appear exactly once.

3) In each of the grid's nine 3x3 sub-boxes, the numbers 1 through 9 must appear
exactly once.

Empty cells are indicated by the '.' character.

Example 1:
    Input: board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]
    Output: [
        ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
        ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
        ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
        ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
        ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
        ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
        ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
        ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
        ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
    ]
    Explanation:
        The Input and Output boards are shown above.

Example 2:
    Input: board = [
        [".", ".", ".", ".", ".", ".", "7", ".", "."],
        ["7", ".", "5", ".", ".", ".", "9", ".", "."],
        [".", ".", ".", "9", "7", "5", "4", "3", "1"],
        ["9", ".", ".", ".", "4", "1", ".", ".", "7"],
        [".", "5", ".", "8", ".", "7", "6", "4", "."],
        [".", "7", ".", ".", "2", ".", ".", ".", "."],
        [".", "4", ".", ".", ".", ".", ".", "6", "9"],
        ["1", "6", ".", "4", "3", ".", ".", ".", "."],
        [".", ".", ".", ".", "6", "2", "3", ".", "4"],
    ]
    Output: [
        ["4", "1", "9", "3", "8", "6", "7", "5", "2"],
        ["7", "3", "5", "2", "1", "4", "9", "8", "6"],
        ["8", "2", "6", "9", "7", "5", "4", "3", "1"],
        ["9", "8", "3", "6", "4", "1", "5", "2", "7"],
        ["2", "5", "1", "8", "9", "7", "6", "4", "3"],
        ["6", "7", "4", "5", "2", "3", "1", "9", "8"],
        ["3", "4", "7", "1", "5", "8", "2", "6", "9"],
        ["1", "6", "2", "4", "3", "9", "8", "7", "5"],
        ["5", "9", "8", "7", "6", "2", "3", "1", "4"],
    ]
    Explanation:
        The Input and output board are shown above.

Constraints:
    board.length = 9
    board[i].length = 9
    board[i][j] is a digit or '.'
    It is guaranteed that input board has only one solution.

Worked example:
    1. If a row is "53467891.", its only missing digit is 2.
    2. Place 2 if its column and 3 x 3 box also allow it, then continue to the
       next blank.

Source: https://takeuforward.org/practice/dsa/sudoko-solver
"""

# =====================================================
# Solution:
# Approach: Fill the next blank with DFS and Sudoku constraint checks.
# Pattern: Check the row, column, and box before committing a trial digit.


class Solution:
    """
    Steps:
    - Find an empty cell and try digits allowed by its row, column, and box.
    - Recurse after each assignment. Restore the blank on failure.
    - A board with no empty cells is solved.

    Related: N Queen.
    """

    def solveSudoku(self, board):
        self.solve(board)

    # Recursive method to solve the Sudoku
    def solve(self, board):
        # Size of the board
        n = 9
        for i in range(n):
            for j in range(n):
                # Empty cell found
                if board[i][j] == '.':
                    for digit in '123456789':
                        # Check if digit can be placed
                        if self.are_rules_met(board, i, j, digit):
                            # Place digit
                            board[i][j] = digit
                            # Recur to place next digits
                            if self.solve(board):
                                return True
                            else:
                                # Reset if placing digit doesn't solve Sudoku
                                board[i][j] = '.'
                    # If no digit can be placed, return False
                    return False
        # Sudoku solved
        return True

    # Method to check if placing a digit follows Sudoku rules
    def are_rules_met(self, board, row, col, digit):
        for i in range(9):
            if board[row][i] == digit or board[i][col] == digit:
                # Digit already in row or column
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == digit:
                    # Digit already in 3x3 sub-box
                    return False
        # Digit can be placed
        return True

# TC: O(9^E) search for E blank cells.
# SC: O(E) stack.
