"""
Unique paths II

Given an m x n 2d array named matrix, where each cell is either 0 or 1. Return
the number of unique ways to go from the top-left cell (matrix[0][0]) to the
bottom-right cell (matrix[m-1][n-1]). A cell is blocked if its value is 1, and
no path is possible through that cell.

Movement is allowed in only two directions from a cell - right and bottom.

Example 1:
    Input: matrix = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    Output: 2
    Explanation:
        The two possible paths are:
        1) down -> down-> right -> right
        2) right -> right -> down -> down

Example 2:
    Input: matrix = [[0, 0, 0], [0, 0, 1], [0, 1, 0]]
    Output: 0
    Explanation:
        There is no way to reach the bottom-right cell.

Constraints:
    m == number of rows in matrix
    n == number of columns in matrix
    1 <= n, m <= 100
    Value of each cell in matrix is either 0 or 1
    The answer will not exceed 10^9

Worked example:
    1. In a 2 by 2 grid, block the lower-left cell.
    2. Only right then down reaches the lower-right cell, so there is one path.

Source:
https://takeuforward.org/practice/dsa/unique-paths-ii
"""

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Grid unique paths.
    """

    # Function to solve the problem using recursion
    def func(self, i, j, matrix):
        # Base case
        if i >= 0 and j >= 0 and matrix[i][j] == 1:
            return 0
        if i == 0 and j == 0:
            return 1
        if i < 0 or j < 0:
            return 0

        # Calculate the number of ways by
        # moving up and left recursively.
        up = self.func(i - 1, j, matrix)
        left = self.func(i, j - 1, matrix)

        # Return the total ways
        return up + left

    # Function to find all unique paths to reach
    # matrix[m-1][n-1] from matrix[0][0] with obstacles
    def uniquePathsWithObstacles(self, matrix):
        m = len(matrix)
        n = len(matrix[0])

        # Return the total number of paths
        return self.func(m - 1, n - 1, matrix)

# SC: O((M-1)+(N-1)).

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Grid unique paths.
    """

    def func(self, i, j, matrix, dp):
        # Base cases
        if i < 0 or j < 0 or matrix[i][j] == 1:
            return 0
        elif i == 0 and j == 0:
            return 1

        # If the result is already computed, return it
        if dp[i][j] != -1:
            return dp[i][j]

        # Calculate the number of ways by
        # moving up and left recursively.
        up = self.func(i - 1, j, matrix, dp)
        left = self.func(i, j - 1, matrix, dp)

        # Return the total ways
        dp[i][j] = up + left
        return dp[i][j]

    # Function to find all unique paths to reach
    # matrix[m-1][n-1] from matrix[0][0] with obstacles
    def uniquePathsWithObstacles(self, matrix):
        m, n = len(matrix), len(matrix[0])

        # Initialize DP table to memoize results
        dp = [[-1] * n for _ in range(m)]

        # Return the total number of paths
        return self.func(m - 1, n - 1, matrix, dp)

# TC: O(M*N).
# SC: O((N-1)+(M-1)).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Grid unique paths.
    """

    # Function to solve the problem using tabulation
    def func(self, m, n, matrix, dp):
        for i in range(n):
            for j in range(m):

                # Base conditions
                if matrix[i][j] == 1:
                    # If there's an obstacle at the
                    # cell, no paths can pass through it
                    dp[i][j] = 0
                    continue
                if i == 0 and j == 0:
                    # If we are at the starting
                    # point, there is one path to it
                    dp[i][j] = 1
                    continue

                up = 0
                left = 0

                # Check if we can move up and left
                # (if not at the edge of the maze)
                if i > 0:
                    up = dp[i - 1][j]
                if j > 0:
                    left = dp[i][j - 1]

                # Total number of paths to reach (i, j)
                # is the sum of paths from above and left
                dp[i][j] = up + left

        # The final result is stored in dp[n-1][m-1],
        # which represents the destination
        return dp[n - 1][m - 1]

    # Function to find all unique paths to reach
    # matrix[m-1][n-1] from matrix[0][0] with obstacles
    def uniquePathsWithObstacles(self, matrix):
        m = len(matrix[0])
        n = len(matrix)

        # Initialize DP table to memoize results
        dp = [[0] * m for _ in range(n)]

        # Return the total number of paths
        return self.func(m, n, matrix, dp)

# TC: O(M*N).
# SC: O(M*N).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Grid unique paths.
    """

    # Function to solve the problem using tabulation
    def func(self, m, n, matrix):

        prev = [0] * n
        curr = [0] * n

        for i in range(m):
            for j in range(n):

                # Base conditions
                if matrix[i][j] == 1:
                    # If there's an obstacle at the
                    # cell, no paths can pass through it
                    curr[j] = 0
                    continue
                if i == 0 and j == 0:
                    # If we are at the starting
                    # point, there is one path to it
                    curr[j] = 1
                    continue

                up = 0
                left = 0

                # Check if we can move up and left
                # (if not at the edge of the maze)
                if i > 0:
                    up = prev[j]
                if j > 0:
                    left = curr[j - 1]

                # Total number of paths to reach (i, j)
                # is the sum of paths from above and left
                curr[j] = up + left

            prev = curr[:]

        # The final result is stored in dp[m-1][n-1],
        # which represents the destination
        return prev[n - 1]

    # Function to find all unique paths to reach
    # matrix[m-1][n-1] from matrix[0][0] with obstacles
    def uniquePathsWithObstacles(self, matrix):
        m = len(matrix)
        n = len(matrix[0])

        # Return the total number of paths
        return self.func(m, n, matrix)

# TC: O(M*N).
# SC: O(N).
