"""
Matrix chain multiplication

Given a chain of matrices A_1, A_2, A_3,.....A_n, you have to figure out the
most efficient way to multiply these matrices. In other words, determine where
to place parentheses to minimize the number of multiplications.

Given an array nums of size n. Dimension of matrix A_i ( 0 < i < n ) is nums[i -
1] x nums[i].Find a minimum number of multiplications needed to multiply the
chain.

Example 1:
    Input: nums = [10, 15, 20, 25]
    Output: 8000
    Explanation: There are two ways to multiply the chain - A1*(A2*A3) or
        (A1*A2)*A3.
        If we multiply in order- A1*(A2*A3), then number of multiplications
        required are 11250.
        If we multiply in order- (A1*A2)*A3, then number of multiplications
        required are 8000.
        Thus minimum number of multiplications required is 8000.

Example 2:
    Input: nums = [4, 2, 3]
    Output: 24
    Explanation: There is only one way to multiply the chain - A1*A2.
        Thus minimum number of multiplications required is 24.

Constraints:
    2 <= n <= 100
    1 <= nums[i] <= 100

Worked example:
    1. Matrices 10x20, 20x30, and 30x40 can multiply A and B first.
    2. That costs 6,000 plus 12,000 for the final product, totaling 18,000.

Source:
https://takeuforward.org/practice/dsa/matrix-chain-multiplication
"""

import sys

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Burst balloons.
    """

    # Recursive function to compute the
    # minimum cost of matrix multiplication
    def func(self, arr, i, j):
        # Base case: When there is only one
        # matrix, no multiplication is needed
        if i == j:
            return 0

        mini = float('inf')

        # Partition the matrices between i and j
        for k in range(i, j):
            # Compute the cost of multiplying matrices
            # from i to k and from k+1 to j and add cost
            # of multiplying the two resulting matrices
            ans = (
                self.func(arr, i, k) + self.func(arr, k + 1, j) + arr[i - 1] *
                arr[k] * arr[j]
            )

            # Update the minimum cost
            mini = min(mini, ans)

        return mini

    def matrixMultiplication(self, nums):
        N = len(nums)

        # Starting index of the matrix chain
        i = 1

        # Ending index of the matrix chain
        j = N - 1

        # Call the recursive function
        return self.func(nums, i, j)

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

    Related: Burst balloons.
    """

    def __init__(self):
        self.dp = None
    # Recursive function to compute the
    # minimum cost of matrix multiplication
    def func(self, arr, i, j):
        # Base case: When there is only one
        # matrix, no multiplication is needed
        if i == j:
            return 0

        # Check if the subproblem is already calculated
        if self.dp[i][j] != -1:
            return self.dp[i][j]

        mini = float('inf')

        # Partition the matrices between i and j
        for k in range(i, j):
            # Compute the cost of multiplying
            # matrices from i to k and from k+1 to j
            ans = (
                self.func(arr, i, k) + self.func(arr, k + 1, j) + arr[i - 1] *
                arr[k] * arr[j]
            )

            # Update the minimum cost
            mini = min(mini, ans)

        # Store and return the minimum cost found
        self.dp[i][j] = mini
        return mini

    # Function to set up the parameters
    # and call the recursive function
    def matrixMultiplication(self, arr):
        N = len(arr)

        # Starting index of the matrix chain
        i = 1

        # Ending index of the matrix chain
        j = N - 1

        self.dp = [[-1] * N for _ in range(N)]

        # Call the recursive function
        return self.func(arr, i, j)

# TC: O(N*N*N).
# SC: O(N*N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class Solution:
    """
    Steps:
    - Define a 2D array dp where dp[i][j] represents the minimum cost of
      multiplying the chain of matrices from index i to index j.
    - Initialize the diagonal elements of the dp array to 0, as a single matrix
      requires no multiplication.
    - Iterate over the length of the chain, starting from 2 up to the length of
      the matrix array.

    Related: Burst balloons.
    """

    def matrixMultiplication(self, nums):
        n = len(nums)
        dp = [[float('inf')] * n for _ in range(n)]

        # A single matrix needs no multiplication cost
        for i in range(1, n):
            dp[i][i] = 0

        # Filling the dp array
        for length in range(2, n):  # length of the chain
            for i in range(1, n - length + 1):
                j = i + length - 1
                for k in range(i, j):
                    cost = (
                        dp[i][k] + dp[k + 1][j] + nums[i - 1] * nums[k] *
                        nums[j]
                    )
                    if cost < dp[i][j]:
                        dp[i][j] = cost

        # The result is in dp[1][n-1]
        return dp[1][n - 1]

# TC: O(N^3).
# SC: O(N^2).
