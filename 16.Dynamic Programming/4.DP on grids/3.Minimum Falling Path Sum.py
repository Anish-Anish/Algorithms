"""
Minimum Falling Path Sum

Given a 2d array called matrix consisting of integer values. Return the minimum
path sum that can be obtained by starting at any cell in the first row and
ending at any cell in the last row.

Movement is allowed only to the bottom, bottom-right, or bottom-left cell of the
current cell.

Example 1:
    Input: matrix = [[1, 2, 10, 4], [100, 3, 2, 1], [1, 1, 20, 2], [1, 2, 2, 1]]
    Output: 6
    Explanation:
        One optimal route can be:-
        Start at 1st cell of 1st row -> bottom-right -> bottom -> bottom-left.

Example 2:
    Input: matrix = [[1, 4, 3, 1], [2, 3, -1, -1], [1, 1, -1, 8]]
    Output: -1
    Explanation:
        One optimal route can be:-
        Start at 4th cell of 1st row -> bottom-left -> bottom.

Constraints:
    m == number of rows in matrix
    n == number of columns in matrix
    1 <= n, m <= 100
    -1000 <= matrix[i][j] <= 1000
    The answer will not exceed 10^9

Worked example:
    1. For [[2, 1], [3, 4]], start at top-row value 1.
    2. Move diagonally to 3. The path sum of 4 is the smallest.

Source:
https://takeuforward.org/practice/dsa/minimum-falling-path-sum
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

    # Function to recursively find the
    # minimum path sum for a given cell
    def func(self, i, j, m, matrix):
        # Base Conditions
        if j < 0 or j >= m:
            return int(1e9)
        if i == 0:
            return matrix[0][j]

        # Calculate the minimum path sum by
        # considering three possible directions:
        # up, left diagonal, and right diagonal
        up = matrix[i][j] + self.func(i - 1, j, m, matrix)
        left_diagonal = matrix[i][j] + self.func(i - 1, j - 1, m, matrix)
        right_diagonal = matrix[i][j] + self.func(i - 1, j + 1, m, matrix)

        # Return the minimum of the three paths
        return min(up, min(left_diagonal, right_diagonal))

    # Function to find the minimum path sum in given matrix
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        mini = float('inf')

        # Iterate through each cell in the first row to
        # find minimum path sum starting from each of them
        for j in range(m):
            ans = self.func(n - 1, j, m, matrix)
            mini = min(mini, ans)

        # Return the minimum path sum
        return mini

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

    Related: Unique paths II.
    """

    # Function to recursively find the
    # minimum path sum for a given cell
    def func(self, i, j, m, matrix, dp):
        # Base Conditions
        if j < 0 or j >= m:
            return int(1e9)
        if i == 0:
            return matrix[0][j]

        # If the result for this cell is
        # already calculated, return it
        if dp[i][j] != -1:
            return dp[i][j]

        # Calculate the minimum path sum by
        # considering three possible directions:
        # up, left diagonal, and right diagonal
        up = matrix[i][j] + self.func(i - 1, j, m, matrix, dp)
        left_diagonal = matrix[i][j] + self.func(i - 1, j - 1, m, matrix, dp)
        right_diagonal = matrix[i][j] + self.func(i - 1, j + 1, m, matrix, dp)

        # Store the minimum of the three paths in dp
        dp[i][j] = min(up, min(left_diagonal, right_diagonal))
        return dp[i][j]

    # Function to find the minimum path sum in given matrix
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        # Memoization table to store computed results
        dp = [[-1] * m for _ in range(n)]

        mini = float('inf')

        # Iterate through each cell in the first row to
        # find minimum path sum starting from each of them
        for j in range(m):
            ans = self.func(n - 1, j, m, matrix, dp)
            mini = min(mini, ans)

        # Return the minimum path sum
        return mini

# TC: O(N*M).
# SC: O(N*M).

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

    def minFallingPathSum(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        # Create a 2D DP array to
        # store minimum path sums
        dp = [[0] * m for _ in range(n)]

        # Initialize the first row of dp
        # with values from the matrix
        for j in range(m):
            dp[0][j] = matrix[0][j]

        # Iterate through the matrix rows
        # starting from the second row
        for i in range(1, n):
            for j in range(m):
                # Calculate the minimum path sum for the
                # current cell considering three possible
                # directions: up, left diagonal, and right diagonal

                # Up direction
                up = matrix[i][j] + dp[i - 1][j]

                # Left diagonal direction (if it's a valid move)
                left_diagonal = matrix[i][j]
                if j - 1 >= 0:
                    left_diagonal += dp[i - 1][j - 1]
                else:
                    left_diagonal += float('inf')

                # Right diagonal direction
                right_diagonal = matrix[i][j]
                if j + 1 < m:
                    right_diagonal += dp[i - 1][j + 1]
                else:
                    right_diagonal += float('inf')

                # Store the minimum of the three paths in dp
                dp[i][j] = min(up, min(left_diagonal, right_diagonal))

        # Find the minimum value in the last row of dp, which
        # represents the minimum path sums ending at each cell
        mini = float('inf')
        for j in range(m):
            mini = min(mini, dp[n - 1][j])

        # Minimum path sum is the minimum value in last row
        return mini

# TC: O(N*M).
# SC: O(N*M).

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

    # Function to find the minimum
    # path sum in the given matrix
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        # Represents previous row's minimum path sums
        prev = [0] * m

        # Represents current row's minimum path sums
        cur = [0] * m

        # Initialize the first row (base condition)
        for j in range(m):
            prev[j] = matrix[0][j]

        for i in range(1, n):
            for j in range(m):
                # Calculate the minimum path sum for the
                # current cell considering three possible
                # directions: up, left diagonal, and right diagonal

                # Up direction
                up = matrix[i][j] + prev[j]

                # Left diagonal direction
                leftDiagonal = matrix[i][j]
                if j - 1 >= 0:
                    leftDiagonal += prev[j - 1]
                else:
                    leftDiagonal += float('inf')

                # Right diagonal direction
                rightDiagonal = matrix[i][j]
                if j + 1 < m:
                    rightDiagonal += prev[j + 1]
                else:
                    rightDiagonal += float('inf')

                # Store the minimum of the
                # three paths in the current row
                cur[j] = min(up, min(leftDiagonal, rightDiagonal))

            # Update the 'prev' array with the values
            # from the 'cur' array for the next iteration
            prev = cur[:]

        # Find the minimum value in the last row of 'prev',
        # which represents minimum path sums ending at each cell
        mini = float('inf')
        for j in range(m):
            mini = min(mini, prev[j])

        # The minimum path sum is the minimum
        # value in the last row of 'prev'
        return mini

# TC: O(N*M).
# SC: O(M).
