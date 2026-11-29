"""
Grid unique paths

Given two integers m and n, representing the number of rows and columns of a 2d
array named matrix. Return the number of unique ways to go from the top-left
cell (matrix[0][0]) to the bottom-right cell (matrix[m-1][n-1]).

Movement is allowed only in two directions from a cell: right and bottom.

Example 1:
    Input: m = 3, n = 2
    Output: 3
    Explanation:
        There are 3 unique ways to go from the top left to the bottom right
        cell.
        1) right -> down -> down
        2) down -> right -> down
        3) down -> down -> right

Example 2:
    Input: m = 2, n = 4
    Output: 4
    Explanation:
        There are 4 unique ways to go from the top left to the bottom right
        cell.
        1) down -> right -> right -> right
        2) right -> down -> right -> right
        3) right -> right -> down -> right
        4) right -> right -> right -> down

Constraints:
    1 <= n, m <= 100
    The answer will not exceed 10^9

Worked example:
    1. A 2 by 3 grid needs two right moves and one down move.
    2. Place the down move first, second, or third, giving three paths.

Source:
https://takeuforward.org/practice/dsa/grid-unique-paths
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

    Related: Unique paths II.
    """

    #Function to solve the problem using recursion
    def func(self, i, j):
        # Base case
        if i == 0 and j == 0:
            return 1

        # If we go out of bounds, there are no ways
        if i < 0 or j < 0:
            return 0

        # Calculate the number of ways by
        # moving up and left recursively
        up = self.func(i - 1, j)
        left = self.func(i, j - 1)

        # Return the total ways
        return up + left

    # Function to count the total ways
    # to reach (0,0) from (m-1,n-1)
    def uniquePaths(self, m, n):
        # Return the total count (0-based indexing)
        return self.func(m - 1, n - 1)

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

    Related: Unique paths II.
    """

    #Function to solve the problem using recursion
    def func(self, i, j, dp):
        # Base case
        if i == 0 and j == 0:
            return 1

        # If we go out of bounds, there are no ways
        if i < 0 or j < 0:
            return 0

        # If we have already calculated the number
        # of ways for this cell, return it from dp array.
        if dp[i][j] != -1:
            return dp[i][j]

        # Calculate the number of ways by
        # moving up and left recursively
        up = self.func(i - 1, j, dp)
        left = self.func(i, j - 1, dp)

        # Store the result in dp array and return it.
        dp[i][j] = up + left
        return dp[i][j]

    # Function to count the total ways
    # to reach (0,0) from (m-1,n-1)
    def uniquePaths(self, m, n):
        # Initialize a memoization array
        # to store intermediate results.
        dp = [[-1 for j in range(n)] for i in range(m)]

        # Return the total count (0-based indexing)
        return self.func(m - 1, n - 1, dp)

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

    Related: Unique paths II.
    """

    # Function to solve the problem using tabulation
    def func(self, m, n, dp):
        # Loop through the grid using two nested loops
        for i in range(m):
            for j in range(n):
                # Base condition
                if i == 0 and j == 0:
                    dp[i][j] = 1
                    # Skip the rest of the loop and
                    # continue with the next iteration.
                    continue

                # Initialize variables to store the number
                # of ways from cell above (up) and left (left)
                up = 0
                left = 0

                # If we are not at first row (i > 0), update
                # 'up' with the value from the cell above
                if i > 0:
                    up = dp[i - 1][j]

                # If we are not at the first column (j > 0),
                # update 'left' with value from the cell to left
                if j > 0:
                    left = dp[i][j - 1]

                # Calculate the number of ways to reach the
                # current cell by adding 'up' and 'left'
                dp[i][j] = up + left

        # The result is stored in bottom-right cell (m-1, n-1)
        return dp[m - 1][n - 1]

    # Function to count the total ways
    # to reach (0,0) from (m-1,n-1)
    def uniquePaths(self, m, n):
        # Initialize a memoization table (dp)
        # to store the results of subproblems
        dp = [[0 for _ in range(n)] for _ in range(m)]

        # Return the total count (0-based indexing)
        return self.func(m, n, dp)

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

    Related: Unique paths II.
    """

    # Function to solve the problem using space optimization
    def func(self, m, n):
        # Create a list to represent
        # the previous row of the grid
        prev = [0] * n

        # Iterate through the rows of the grid
        for i in range(m):
            # Create a temporary list
            # to represent the current row
            temp = [0] * n

            for j in range(n):
                # Base case
                if i == 0 and j == 0:
                    temp[j] = 1
                    continue

                # Initialize variables to store the number
                # of ways from the cell above (up) and left (left)
                up = prev[j] if i > 0 else 0
                left = temp[j - 1] if j > 0 else 0

                # Calculate the number of ways to reach
                # the current cell by adding 'up' and 'left'
                temp[j] = up + left

            # Update the previous list with
            # values calculated for the current row
            prev = temp

        # The result is stored in the last
        # cell of the previous row (n-1)
        return prev[-1]

    # Function to count the total ways
    # to reach (0,0) from (m-1,n-1)
    def uniquePaths(self, m, n):
        # Return the total count (0-based indexing)
        return self.func(m, n)

# TC: O(M*N).
# SC: O(N).
