"""
Count Square Submatrices with All Ones

You are given a binary matrix matrix containing only 0s and 1s.

Your task is to find the total number of square submatrices that contain only
1s.

A square submatrix can have any valid size, such as 1 × 1, 2 × 2, 3 × 3, and so
on. Each square is counted separately based on its position in the matrix.

Return the total number of such square submatrices.

Example 1:
    Input: matrix = [ [1, 1, 1], [1, 1, 1], [0, 1, 1] ]
    Output: 11
    Explanation:
        There are:
        8 squares of size 1 × 1
        3 squares of size 2 × 2
        0 squares of size 3 × 3
        Therefore: 8+3 =11

Example 2:
    Input: matrix = [ [1, 0, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0] ]
    Output: 13
    Explanation:
        There are 10 individual 1 × 1 squares.
        There is also 3 square of size 2 × 2.
        So total count is 13.

Constraints:
    1 <= matrix.length <= 300
    1 <= matrix[0].length <= 300
    0 <= matrix[i][j] <= 1

Worked example:
    1. In a 2 by 2 grid of ones, each cell ends a 1 by 1 square.
    2. The lower-right also ends one 2 by 2 square, giving a total of five.

Source:
https://takeuforward.org/practice/dsa/count-square-submatrices-with-all-one
"""

# =====================================================
# Brute Force:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForce:
    """
    Steps:
    - Scan candidates directly.
    - A direct scan is practical when the candidate set is small.

    Related: Cherry pickup II.
    """

    # Returns whether the selected square contains only ones.
    def is_all_ones(
        self, matrix: list[list[int]], start_row: int, start_col: int, size: int
    ) -> bool:
        # Inspect every row inside the selected square.
        for row in range(start_row, start_row + size):
            # Inspect every column inside the selected square.
            for col in range(start_col, start_col + size):
                # A zero cell makes the whole square invalid.
                if matrix[row][col] == 0:
                    return False

        return True

    # Returns the number of square submatrices containing only ones.
    def countSquares(self, matrix: list[list[int]]) -> int:
        rows: int = len(matrix)
        cols: int = len(matrix[0])
        total_squares: int = 0

        # Choose every possible top-left row.
        for start_row in range(rows):
            # Choose every possible top-left column.
            for start_col in range(cols):
                max_size: int = min(rows - start_row, cols - start_col)

                # Try every square size that remains inside the matrix.
                for size in range(1, max_size + 1):
                    # A fully one-filled square contributes one answer.
                    if self.is_all_ones(matrix, start_row, start_col, size):
                        total_squares += 1

        return total_squares

# TC: O(N × M × S³).
# SC: O(1).

# =====================================================
# Better:
# Approach: Count all-one squares ending at each cell using three neighbors.
# Pattern: The smallest neighbor square limits how far a square can extend.


class SolutionBetter:
    """
    Steps:
    - Count all-one squares ending at each cell using three neighbors.
    - The smallest neighbor square limits how far a square can extend.

    Related: Cherry pickup II.
    """

    # Returns the number of ones inside the selected square.
    def square_sum(
        self, prefix: list[list[int]], start_row: int, start_col: int, size: int
    ) -> int:
        bottom: int = start_row + size
        right: int = start_col + size

        return (
            prefix[bottom][right]
            - prefix[start_row][right]
            - prefix[bottom][start_col]
            + prefix[start_row][start_col]
        )

    # Returns the number of square submatrices containing only ones.
    def countSquares(self, matrix: list[list[int]]) -> int:
        rows: int = len(matrix)
        cols: int = len(matrix[0])
        prefix: list[list[int]] = (
            [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]
        )

        # Build prefix sums row by row.
        for row in range(1, rows + 1):
            # Build prefix sums column by column.
            for col in range(1, cols + 1):
                prefix[row][col] = (
                    matrix[row - 1][col - 1]
                    + prefix[row - 1][col]
                    + prefix[row][col - 1]
                    - prefix[row - 1][col - 1]
                )

        total_squares: int = 0

        # Choose every possible top-left row.
        for start_row in range(rows):
            # Choose every possible top-left column.
            for start_col in range(cols):
                max_size: int = min(rows - start_row, cols - start_col)

                # Try every square size that remains inside the matrix.
                for size in range(1, max_size + 1):
                    needed_sum: int = size * size

                    # Equal sum means every cell in the square is one.
                    if (
                        self.square_sum(prefix, start_row, start_col, size) ==
                        needed_sum
                    ):
                        total_squares += 1

        return total_squares

# TC: O(N × M × S).
# SC: O(N × M).

# =====================================================
# Optimal:
# Approach: Count all-one squares ending at each cell using three neighbors.
# Pattern: The smallest neighbor square limits how far a square can extend.


class Solution:
    """
    Steps:
    - Count all-one squares ending at each cell using three neighbors.
    - The smallest neighbor square limits how far a square can extend.

    Related: Cherry pickup II.
    """

    # Returns the number of square submatrices containing only ones.
    def countSquares(self, matrix: list[list[int]]) -> int:
        rows: int = len(matrix)
        cols: int = len(matrix[0])
        dp: list[list[int]] = [[0 for _ in range(cols)] for _ in range(rows)]
        total_squares: int = 0

        # Process every row from top to bottom.
        for row in range(rows):
            # Process every column from left to right.
            for col in range(cols):
                # A zero cell cannot end an all-ones square.
                if matrix[row][col] == 0:
                    dp[row][col] = 0
                # A border one can form only a 1 x 1 square.
                elif row == 0 or col == 0:
                    dp[row][col] = 1
                # An inner one extends the smallest neighboring square.
                else:
                    dp[row][col] = 1 + min(
                        dp[row - 1][col],
                        dp[row][col - 1],
                        dp[row - 1][col - 1],
                    )

                total_squares += dp[row][col]

        return total_squares

# TC: O(N × M).
# SC: O(N × M).
