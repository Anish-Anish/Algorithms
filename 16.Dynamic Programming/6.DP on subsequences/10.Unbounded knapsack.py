"""
Unbounded knapsack

Given two integer arrays, val and wt, each of size N, representing the values
and weights of N items respectively, and an integer W, representing the maximum
capacity of a knapsack, determine the maximum value achievable by selecting a
subset of the items such that the total weight of the selected items does not
exceed the knapsack capacity W. The goal is to maximize the sum of the values of
the selected items while keeping the total weight within the knapsack's
capacity.

An infinite supply of each item can be assumed.

Example 1:
    Input: val = [5, 11, 13], wt = [2, 4, 6], W = 10
    Output: 27
    Explanation: Select 2 items with weights 4 and 1 item with weight 2 for a
        total value of 11+11+5 = 27.

Example 2:
    Input: val = [10, 40, 50, 70], wt = [1, 3, 4, 5], W = 8
    Output: 110
    Explanation: Select items with weights 3 and 5 for a total value of 40 + 70
        = 110.

Constraints:
    1 <= N <= 500
    1 <= W <= 1000
    1 <= wt[i] <= 500
    1 <= val[i] <= 500

Worked example:
    1. With weights [2, 3], values [3, 4], and capacity 4, take the first type
       twice.
    2. That gives value 6, which beats taking the weight-3 item.

Source:
https://takeuforward.org/practice/dsa/unbounded-knapsack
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

    Related: Coin change II.
    """

    #Function to solve the unbounded knapsack problem
    def func(self, wt, val, ind, W):
        # Base case: if we're at the first item
        if ind == 0:
            # Calculate and return the maximum
            # value for the given weight limit
            return (W // wt[0]) * val[0]

        # Calculate the maximum value
        # without taking the current item
        not_taken = self.func(wt, val, ind - 1, W)

        # Calculate the maximum value
        # by taking the current item
        taken = float('-inf')
        if wt[ind] <= W:
            taken = val[ind] + self.func(wt, val, ind, W - wt[ind])

        # Store the maximum value in
        # the DP table and return it
        return max(not_taken, taken)

    # Function to solve the unbounded knapsack problem
    def unboundedKnapsack(self, wt, val, n, W):

        # Call the utility function
        # to calculate the maximum value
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

    Related: Coin change II.
    """

    #Function to solve the unbounded knapsack problem
    def func(self, wt, val, ind, W, dp):
        # Base case: if we're at the first item
        if ind == 0:
            # Calculate and return the maximum
            # value for the given weight limit
            return (W // wt[0]) * val[0]

        # If the result for this index and weight
        # limit is already calculated, return it
        if dp[ind][W] != -1:
            return dp[ind][W]

        # Calculate the maximum value
        # without taking the current item
        not_taken = self.func(wt, val, ind - 1, W, dp)

        # Calculate the maximum value
        # by taking the current item
        taken = float('-inf')
        if wt[ind] <= W:
            taken = val[ind] + self.func(wt, val, ind, W - wt[ind], dp)

        # Store the maximum value in
        # the DP table and return it
        dp[ind][W] = max(not_taken, taken)
        return dp[ind][W]

    # Function to solve the unbounded knapsack problem
    def unboundedKnapsack(self, wt, val, n, W):
        dp = [[-1] * (W + 1) for _ in range(n)]

        # Call the utility function
        # to calculate the maximum value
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

    Related: Coin change II.
    """

    # Function to solve the unbounded knapsack problem
    def unboundedKnapsack(self, wt, val, n, W):
        dp = [[0] * (W + 1) for _ in range(n)]

        # Base Condition
        for i in range(wt[0], W + 1):
            # Calculate maximum value for the first item
            dp[0][i] = (i // wt[0]) * val[0]

        for ind in range(1, n):
            for cap in range(W + 1):
                # Maximum value without taking current item
                not_taken = dp[ind - 1][cap]

                taken = float('-inf')
                if wt[ind] <= cap:
                    # Maximum value by taking current item
                    taken = val[ind] + dp[ind][cap - wt[ind]]

                # Store the maximum value in the DP table
                dp[ind][cap] = max(not_taken, taken)

        # Return the maximum value considering
        # all items and the knapsack capacity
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

    Related: Coin change II.
    """

    # Function to solve the unbounded knapsack problem
    def unboundedKnapsack(self, wt, val, n, W):
        # Create a list to store current DP state
        cur = [0] * (W + 1)

        # Base Condition
        for i in range(wt[0], W + 1):
            # Calculate the maximum value for first item
            cur[i] = (i // wt[0]) * val[0]

        for ind in range(1, n):
            for cap in range(W + 1):
                # Maximum value without taking current item
                notTaken = cur[cap]

                taken = float('-inf')
                if wt[ind] <= cap:
                    # Maximum value by taking current item
                    taken = val[ind] + cur[cap - wt[ind]]

                # Store the maximum value in the current DP state
                cur[cap] = max(notTaken, taken)

        # Return the maximum value considering
        # all items and the knapsack capacity
        return cur[W]

# TC: O(N*W).
# SC: O(W).
