"""
0 and 1 Knapsack

Given two integer arrays, val and wt, each of size n, which represent the values
and weights of n items respectively, and an integer W representing the maximum
capacity of a knapsack, determine the maximum value achievable by selecting a
subset of the items such that the total weight of the selected items does not
exceed the knapsack capacity W.

Each item can either be picked in its entirety or not picked at all (0-1
property). The goal is to maximize the sum of the values of the selected items
while keeping the total weight within the knapsack's capacity.

Example 1:
    Input: val = [60, 100, 120], wt = [10, 20, 30], W = 50
    Output: 220
    Explanation: Select items with weights 20 and 30 for a total value of 100 +
        120 = 220.

Example 2:
    Input: val = [10, 40, 30, 50], wt = [5, 4, 6, 3], W = 10
    Output: 90
    Explanation: Select items with weights 4 and 3 for a total value of 40 + 50
        = 90.

Constraints:
    1 <= N <= 500
    1 <= W <= 1000
    1 <= wt[i] <= 500
    1 <= val[i] <= 500

Worked example:
    1. With weights [2, 3], values [3, 5], and capacity 3, the items cannot both
       fit.
    2. Take the weight-3 item for value 5.

Source:
https://takeuforward.org/practice/dsa/0-and-1-knapsack
"""

W = 5

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Count partitions with given difference.
    """

    # Function to solve 0/1 Knapsack problem using memoization
    def func(self, wt, val, ind, W):
        # Base case: If there are no items left
        # or the knapsack has no capacity, return 0
        if ind < 0 or W == 0:
            return 0

        # Calculate the maximum value by either
        # excluding the current item or including it
        notTaken = self.func(wt, val, ind - 1, W)

        taken = 0
        # Check if the current item can be included
        # without exceeding the knapsack's capacity
        if wt[ind] <= W:
            taken = val[ind] + self.func(wt, val, ind - 1, W - wt[ind])

        # Return the result
        return max(notTaken, taken)

    # Function to solve the 0/1 Knapsack problem
    def knapsack01(self, wt, val, n, W):
        return self.func(wt, val, n - 1, W)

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

    Related: Count partitions with given difference.
    """

    # Function to solve the 0/1 Knapsack problem with arrays
    def func(self, wt, val, ind, W, dp):
        # Base case: If there are no items left
        # or the knapsack has no capacity, return 0
        if ind < 0 or W == 0:
            return 0

        # If the result for this state is
        # already calculated, return it
        if dp[ind][W] != -1:
            return dp[ind][W]

        # Calculate the maximum value by either
        # excluding the current item or including it
        not_taken = self.func(wt, val, ind - 1, W, dp)
        taken = 0

        # Check if the current item can be included
        # without exceeding the knapsack's capacity
        if wt[ind] <= W:
            taken = val[ind] + self.func(wt, val, ind - 1, W - wt[ind], dp)

        # Store the result in the DP table and return
        dp[ind][W] = max(not_taken, taken)
        return dp[ind][W]

    def knapsack01(self, wt, val, n, W):
        # Initialize DP table with -1
        dp = [[-1 for _ in range(W + 1)] for _ in range(n)]
        return self.func(wt, val, n - 1, W, dp)

# TC: O(N*W).
# SC: O(N*W).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Count partitions with given difference.
    """

    # Function to solve 0/1 Knapsack problem
    def knapsack01(self, wt, val, n, W):
        # Declare a 2D DP table with dimensions
        # n x W+1 and initialize it with zeros
        dp = [[0] * (W + 1) for _ in range(n)]

        # Base condition: Fill in the first row
        # for the weight of the first item
        for i in range(wt[0], W + 1):
            dp[0][i] = val[0]

        # Fill in DP table using a bottom-up approach
        for ind in range(1, n):
            for cap in range(W + 1):
                # Calculate the maximum value by either
                # excluding the current item or including it
                notTaken = dp[ind - 1][cap]
                taken = float('-inf')

                # Check if the current item can be included
                # without exceeding the knapsack's capacity
                if wt[ind] <= cap:
                    taken = val[ind] + dp[ind - 1][cap - wt[ind]]

                # Update the DP table
                dp[ind][cap] = max(notTaken, taken)

        # The final result is in the last cell
        return dp[n - 1][W]

# TC: O(N*W).
# SC: O(N*W).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Count partitions with given difference.
    """

    # Function to solve the 0/1 Knapsack problem
    def knapsack01(self, wt, val, n, W):
        # Initialize a vector 'prev' to represent
        # the previous row of the DP table
        prev = [0] * (W + 1)

        # Base condition: Fill in 'prev'
        # for the weight of the first item
        for i in range(wt[0], W + 1):
            prev[i] = val[0]

        # Fill in the table using a bottom-up approach
        for ind in range(1, n):
            for cap in range(W, -1, -1):
                # Calculate the maximum value by either
                # excluding the current item or including it
                notTaken = prev[cap]
                taken = float('-inf')

                # Check if the current item can be included
                # without exceeding the knapsack's capacity
                if wt[ind] <= cap:
                    taken = val[ind] + prev[cap - wt[ind]]

                # Update 'prev' for the current capacity
                prev[cap] = max(notTaken, taken)

        # The final result is in the
        # last cell of the 'prev' vector
        return prev[W]

# TC: O(N*W).
# SC: O(W).
