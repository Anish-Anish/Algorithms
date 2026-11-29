"""
Triangle

Given a 2d integer array named triangle with n rows. Its first row has 1 element
and each succeeding row has one more element in it than the row above it.

Return the minimum falling path sum from the first row to the last.

Movement is allowed only to the bottom or bottom-right cell from the current
cell.

Example 1:
    Input: triangle = [[1], [1, 2], [1, 2, 4]]
    Output: 3
    Explanation:
        One possible route can be:
        Start at 1st row -> bottom -> bottom.

Example 2:
    Input: triangle = [[1], [4, 7], [4,10, 50], [-50, 5, 6, -100]]
    Output: -42
    Explanation:
        One possible route can be:
        Start at 1st row -> bottom-right -> bottom-right -> bottom-right

Constraints:
    n == number of rows in triangle
    1 <= n <= 200
    -10^4 <= triangle[i][j] <= 10^4
    triangle[0].length == 1
    triangle[i].length = triangle[i-1].length + 1
    The answer will not exceed 10^9

Worked example:
    1. For rows [2], [3, 4], and [6, 5, 7], use 2 -> 3 -> 5.
    2. The minimum sum is 10.

Source:
https://takeuforward.org/practice/dsa/triangle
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

    Related: Minimum Falling Path Sum.
    """

    # Function to find the minimum path sum recursively
    def func(self, i, j, triangle, n):
        # If we're at bottom row, return value of current cell
        if i == n - 1:
            return triangle[i][j]

        # Calculate the sum of two possible paths
        down = triangle[i][j] + self.func(i + 1, j, triangle, n)
        diagonal = triangle[i][j] + self.func(i + 1, j + 1, triangle, n)

        # Return the minimum of the two paths
        return min(down, diagonal)

    # Function to find out the minimum path sum
    def minTriangleSum(self, triangle):
        # Get the number of rows in the triangle
        n = len(triangle)

        # Return the minimum path sum
        return self.func(0, 0, triangle, n)

# SC: O(N).

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Minimum Falling Path Sum.
    """

    # Function to find the minimum path sum using memoization
    def func(self, i, j, triangle, n, dp):
        # If the result for this cell is
        # already calculated, return it
        if dp[i][j] != -1:
            return dp[i][j]

        # If we're at bottom row, return value of current cell
        if i == n - 1:
            return triangle[i][j]

        # Calculate the sum of two possible paths
        down = triangle[i][j] + self.func(i + 1, j, triangle, n, dp)
        diagonal = triangle[i][j] + self.func(i + 1, j + 1, triangle, n, dp)

        # Store the minimum sum in dp and return it
        dp[i][j] = min(down, diagonal)
        return dp[i][j]

    # Function to find out the minimum path sum
    def minTriangleSum(self, triangle):
        # Get the number of rows in the triangle
        n = len(triangle)

        # Initialize a memoization table
        # to store computed results
        dp = [[-1] * n for _ in range(n)]

        # Return the minimum path sum
        return self.func(0, 0, triangle, n, dp)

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

    Related: Minimum Falling Path Sum.
    """

    # Function to find the minimum path sum using tabulation
    def func(self, triangle, n, dp):
        # Initialize the bottom row of dp
        # with the values from the triangle
        for j in range(n):
            dp[n - 1][j] = triangle[n - 1][j]

        # Iterate through the triangle rows in reverse order
        for i in range(n - 2, -1, -1):
            for j in range(i + 1):
                # Calculate the minimum path sum for current cell
                down = triangle[i][j] + dp[i + 1][j]
                diagonal = triangle[i][j] + dp[i + 1][j + 1]

                # Store the minimum of the two possible paths in dp
                dp[i][j] = min(down, diagonal)

        # Top-left cell of dp now contains the minimum path sum
        return dp[0][0]

    # Function to find out the minimum path sum
    def minTriangleSum(self, triangle):
        # Get the number of rows in the triangle
        n = len(triangle)

        # Initialize a memoization table to store computed results
        dp = [[0] * n for _ in range(n)]

        # Return the minimum path sum
        return self.func(triangle, n, dp)

# TC: O(N*N).
# SC: O(N*N).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Minimum Falling Path Sum.
    """

    # Function to find minimum path sum using space optimization
    def func(self, triangle, n):
        # Represents the previous row
        front = [0] * n

        # Represents the current row
        cur = [0] * n

        # Initialize the front array with values
        # from the last row of the triangle
        for j in range(n):
            front[j] = triangle[n - 1][j]

        # Iterate through triangle rows in reverse order
        for i in range(n - 2, -1, -1):
            for j in range(i + 1):
                # Calculate minimum path sum for current cell
                down = triangle[i][j] + front[j]
                diagonal = triangle[i][j] + front[j + 1]

                # Store the minimum of the two
                # possible paths in the current row
                cur[j] = min(down, diagonal)

            # Update front array with the values from current row
            front = cur[:]

        # The front array now contains the minimum path
        # sum from the top to the bottom of the triangle
        return front[0]

    # Function to find out the minimum path sum
    def minTriangleSum(self, triangle):
        # Get the number of rows in the triangle
        n = len(triangle)

        # Return the minimum path sum
        return self.func(triangle, n)

# TC: O(N*N).
# SC: O(N).
