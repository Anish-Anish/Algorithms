"""
N Queen

The challenge of arranging n queens on a n × n chessboard so that no two queens
attack one another is known as the "n-queens puzzle."

Return every unique solution to the n-queens puzzle given an integer n. The
answer can be returned in any sequence.

Every solution has a unique board arrangement for the placement of the n-queens,
where 'Q' and '.' stand for a queen and an empty space, respectively.

Here are the attack rules for N-Queens:

Same Row - No two queens can be in the same row.
Same Column - No two queens can be in the same column.
Same Diagonal (top-left to bottom-right) - No two queens can share the same
diagonal where (row - col) is equal.
Same Anti-Diagonal (top-right to bottom-left) - No two queens can share the same
anti-diagonal where (row + col) is equal.

Example 1:
    Input: n = 4
    Output: [[".Q.." , "...Q" , "Q..." , "..Q."] , ["..Q." , "Q..." , "...Q" ,
        ".Q.."]]
    Explanation:
        There are two possible combinations as shown below.

Example 2:
    Input: n = 2
    Output: [ [] ]
    Explanation:
        There is no possible combination for placing two queens on a board of
        size 2*2.

Constraints:
    1 <= n <= 9

Worked example:
    1. For n = 4, try columns [1, 3, 0, 2] in successive rows, using zero-based
       columns.
    2. Each queen uses a different column and diagonal, so the completed board
       is valid.

Source: https://takeuforward.org/practice/dsa/n-queen
"""

# =====================================================
# Solution:
# Approach: Row-by-row backtracking with column and diagonal scans.
# Pattern: Placing one queen per row leaves only columns and diagonals to check.


class Solution:
    """
    Steps:
    - Check the column and both upward diagonals before placing a queen.
    - Recurse on the next row and remove the queen when returning.
    - Save the board after placing all n queens.

    Related: Sudoku Solver.
    """

    # Check if it's safe to place a queen at board[row][col]
    def isSafe(self, board, row, col):
        r, c = row, col

        # Check for upper left diagonal
        while r >= 0 and c >= 0:
            if board[r][c] == 'Q':
                return False
            r -= 1
            c -= 1

        # Reset to the original position
        r, c = row, col

        # Check for top
        while r >= 0:
            if board[r][c] == 'Q':
                return False
            r -= 1

        # Reset to the original position
        r, c = row, col

        # Check for top right diagonal
        while r >= 0 and c < len(board[0]):
            if board[r][c] == 'Q':
                return False
            r -= 1
            c += 1

        # If no queens are found, it's safe
        return True

    # Function to place queens on the board
    def func(self, row, ans, board):
        # If all columns are filled, add the solution to the answer
        if row == len(board):
            ans.append(["".join(r) for r in board])
            return

        # Try placing a queen in each column for the current row
        for col in range(len(board[0])):
            # Check if it's safe to place a queen
            if self.isSafe(board, row, col):
                # Place the queen
                board[row][col] = 'Q'

                # Recursively place queens in the next rows
                self.func(row + 1, ans, board)

                # Remove the queen and backtrack
                board[row][col] = '.'

    # Solve the N-Queens problem
    def solveNQueens(self, n):
        # List to store the solutions
        ans = []
        # Initialize the board with empty cells
        board = [['.' for _ in range(n)] for _ in range(n)]

        # Start placing queens from the first column
        self.func(0, ans, board)
        return ans

# TC: O(n^2 * n!) upper bound.
# SC: O(n^2) board, excluding output.
