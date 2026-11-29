"""
Cherry pickup II

Given a n x m 2d integer array called matrix where matrix[i][j] represents the
number of cherries you can pick up from the (i, j) cell.Given two robots that
can collect cherries, one is located at the top-leftmost (0, 0) cell and the
other at the top-rightmost (0, m-1) cell.

Return the maximum number of cherries that can be picked by the two robots in
total, following these rules:

Robots that are standing on (i, j) cell can only move to cell (i + 1, j - 1), (i
+ 1, j), or (i + 1, j + 1), if it exists in the matrix.

A robot will pick up all the cherries in a given cell when it passes through
that cell.

If both robots come to the same cell at the same time, only one robot takes the
cherries.

Both robots must reach the bottom row in matrix.

Example 1:
    Input: matrix = [[2, 1, 3], [4, 2, 5], [1, 6, 2], [7, 2, 8]]
    Output: 37
    Explanation:
        Possible left robot path:-
        Start at 0th cell (2) -> down (4) -> down-right (6) ->down-left (7)
        Possible right robot path:-
        Start at 2nd cell (3) -> down (5) -> down (2) -> down (8)

Example 2:
    Input: matrix = [[1, 4, 4, 1], [1, 2, 2, 1], [5, 6, 10, 11], [8, 1, 1, 1]]
    Output: 32
    Explanation:
        Possible left robot path:-
        Start at 0th cell (1) -> down-right (2) -> down (6) ->down-left (8)
        Possible right robot path:-
        Start at 3rd cell (1) -> down-left (2) -> down-right (11) -> down (1)

Constraints:
    n == number of rows in matrix
    m == number of columns in matrix
    2 <= n, m <= 70
    0 <= matrix[i][j] <= 1000

Worked example:
    1. For [[1, 2], [3, 4]], collect both top cells for 3.
    2. Stay in separate columns on the bottom row to collect 7 more, totaling
       10.

Source:
https://takeuforward.org/practice/dsa/cherry-pickup-ii
"""

import copy

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Triangle.
    """

    # Function to find the maximum cherries
    # that can be collected recursively
    def func(self, i, j1, j2, n, m, matrix):
        # Base cases
        if j1 < 0 or j1 >= m or j2 < 0 or j2 >= m:
            return -1e9

        if i == n - 1:
            if j1 == j2:
                return matrix[i][j1]
            else:
                return matrix[i][j1] + matrix[i][j2]

        maxi = -float('inf')

        # Try all possible moves for both positions (j1, j2)
        for di in range(-1, 2):
            for dj in range(-1, 2):
                ans = 0

                if j1 == j2:
                    ans = (
                        matrix[i][j1] + self.func(i + 1, j1 + di, j2 + dj, n, m,
                        matrix)
                    )
                else:
                    ans = (
                        matrix[i][j1] + matrix[i][j2] + self.func(i + 1, j1 +
                        di, j2 + dj, n, m, matrix)
                    )

                # Update the maximum result
                maxi = max(maxi, ans)

        # Return the maximum cherries collected
        return maxi
    # Function to find maximum cherries that can be collected
    def cherryPickup(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        # Return the maximum cherries collected
        return self.func(0, 0, m - 1, n, m, matrix)

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Triangle.
    """

    # Function to find the maximum cherries
    # that can be collected using memoization
    def func(self, i, j1, j2, n, m, matrix, dp):
        # Base cases
        if j1 < 0 or j1 >= m or j2 < 0 or j2 >= m:
            return int(-1e9)

        if i == n - 1:
            if j1 == j2:
                return matrix[i][j1]
            else:
                return matrix[i][j1] + matrix[i][j2]

        # If the result for these indices has
        # already been computed, return it
        if dp[i][j1][j2] != -1:
            return dp[i][j1][j2]

        maxi = int(-1e9)

        # Try all possible moves for both positions (j1, j2)
        for di in range(-1, 2):
            for dj in range(-1, 2):
                ans = 0

                if j1 == j2:
                    ans = (
                        matrix[i][j1] + self.func(i + 1, j1 + di, j2 + dj, n, m,
                        matrix, dp)
                    )
                else:
                    ans = (
                        matrix[i][j1] + matrix[i][j2] + self.func(i + 1, j1 +
                        di, j2 + dj, n, m, matrix, dp)
                    )

                # Update the maximum result
                maxi = max(maxi, ans)

        # Store the maximum cherries
        # collected in the memoization table
        dp[i][j1][j2] = maxi
        return maxi

    # Function to find maximum cherries that can be collected
    def cherryPickup(self, matrix):
        n = len(matrix)
        m = len(matrix[0])


        # Initialize a memoization table with -1 values
        dp = [[[-1 for j in range(m)] for i in range(m)] for k in range(n)]

        # Return the maximum cherries collected
        return self.func(0, 0, m - 1, n, m, matrix, dp)

# TC: O(N*M*M).
# SC: O(N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Triangle.
    """

    # Function to find the maximum cherries
    # that can be collected using tabulation
    def func(self, n, m, matrix):
        # Initialize a 3D DP array to store computed results
        dp = [[[0] * m for _ in range(m)] for _ in range(n)]

        # Initialize the DP array for the last row
        for j1 in range(m):
            for j2 in range(m):
                if j1 == j2:
                    dp[n - 1][j1][j2] = matrix[n - 1][j1]
                else:
                    dp[n - 1][j1][j2] = matrix[n - 1][j1] + matrix[n - 1][j2]

        # Outer nested loops for traversing the DP array
        # from the second-to-last row up to the first row
        for i in range(n - 2, -1, -1):
            for j1 in range(m):
                for j2 in range(m):
                    maxi = float('-inf')

                    # Inner nested loops to try out 9 options
                    for di in range(-1, 2):
                        for dj in range(-1, 2):
                            ans = 0

                            if j1 == j2:
                                ans = matrix[i][j1]
                            else:
                                ans = matrix[i][j1] + matrix[i][j2]

                            # Check if the move is valid
                            if (
                                (j1 + di < 0 or j1 + di >= m) or (j2 + dj < 0 or
                                j2 + dj >= m)
                            ):
                                # A very large negative value
                                # to represent an invalid move
                                ans += -1e9
                            else:
                                ans += dp[i + 1][j1 + di][j2 + dj]

                            # Update the maximum result
                            maxi = max(ans, maxi)

                    # Store the maximum result for
                    # this state in the DP array
                    dp[i][j1][j2] = maxi

        # The maximum cherries that can be collected is
        # stored at the top-left corner of the DP array
        return dp[0][0][m - 1]

    # Function to find the maximum cherries picked
    def cherryPickup(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        # Return the answer
        return self.func(n, m, matrix)

# TC: O((N*M*M)*9).
# SC: O(N*M*M).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Triangle.
    """

    # Function to find the maximum cherries that
    # can be collected using space optimization
    def func(self, n, m, matrix):
        # Declare two 2D lists 'front' and
        # 'cur' to store computed results
        front = [[0]*m for _ in range(m)]
        cur = [[0]*m for _ in range(m)]

        # Initialize 'front' for the last row
        for j1 in range(m):
            for j2 in range(m):
                if j1 == j2:
                    front[j1][j2] = matrix[n - 1][j1]
                else:
                    front[j1][j2] = matrix[n - 1][j1] + matrix[n - 1][j2]

        # Outer nested loops for traversing the DP array
        # from the second-to-last row up to the first row
        for i in range(n - 2, -1, -1):
            for j1 in range(m):
                for j2 in range(m):
                    maxi = float('-inf')

                    # Inner nested loops to try out 9 options
                    for di in [-1, 0, 1]:
                        for dj in [-1, 0, 1]:
                            if 0 <= j1 + di < m and 0 <= j2 + dj < m:
                                ans = matrix[i][j1]
                                if j1 != j2:
                                    ans += matrix[i][j2]
                                ans += front[j1 + di][j2 + dj]
                            else:
                                # A very large negative
                                # value for invalid moves
                                ans = -1e9

                            maxi = max(maxi, ans)

                    # Store the maximum result for
                    # this state in the 'cur' array
                    cur[j1][j2] = maxi

            # Update 'front' with the values
            # from 'cur' for the next iteration
            front = copy.deepcopy(cur)

        # The maximum cherries that can be collected
        # is stored at the top-left corner of the 'front'
        return front[0][m - 1]

    # Function to find the maximum cherries collected
    def cherryPickup(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        # Return the answer
        return self.func(n, m, matrix)

# TC: O((N*M*M)*9).
# SC: O(M*M).
