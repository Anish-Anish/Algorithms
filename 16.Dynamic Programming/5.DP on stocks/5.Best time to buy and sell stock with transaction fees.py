"""
Best time to buy and sell stock with transaction fees

Given an array arr where arr[i] represents the price of a given stock on the ith
day. Additionally, you are given an integer fee representing a transaction fee
for each trade. The task is to determine the maximum profit you can achieve such
that you need to pay a transaction fee for each buy and sell transaction. The
transaction fee is only charged once for each stock purchase and sale.

You may complete as many transactions. You may not engage in multiple
transactions simultaneously (i.e., you must sell the stock before buying again).

Example 1:
    Input: arr = [1, 3, 4, 0, 2], fee = 1
    Output: 3
    Explanation: Buy at day 1, sell at day 3, then, buy at day 4, sell at day 5.
        Profit calculation: ((4 - 1) - 1) + ((2 - 0) - 1) = 2 + 1 = 3.

Example 2:
    Input: arr = [1, 3, 2, 8, 4, 9], fee = 2
    Output: 8
    Explanation: Buy at day 1 (price = 1), sell at day 4 (price = 8), then Buy
        at day 5 (price = 4), sell at day 6 (price = 9),
        Profit calculation: ((9 - 4) - 2) + ((8 - 1) - 2)= 8.

Constraints:
    1 <= n<= 10^5
    0 <= arr[i] ,fee<= 10^4

Worked example:
    1. With [1, 3, 2, 8, 4, 9] and fee 2, buy at 1 and sell at 8 for 5.
    2. Then buy at 4 and sell at 9 for 3 more. Total profit is 8.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Dynamic Programming / DP on stocks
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

    Related: Best time to buy and sell stock IV.
    """

    # Function to find the maximum profit earned using recursion
    def func(self, ind, buy, fee, n, arr):
        # Base case
        if(ind == n):
            return 0

        profit = 0

        # We can buy the stock
        if buy == 0:
            profit = (
                max(0 + self.func(ind + 1, 0, fee, n, arr), (-1)*arr[ind] +
                self.func(ind + 1, 1, fee, n, arr))
            )

        # We can sell the stock
        if buy == 1:
            profit = (
                max(0 + self.func(ind + 1, 1, fee, n, arr), arr[ind]-fee +
                self.func(ind + 1, 0, fee, n, arr))
            )

        # Return the calculated profit
        return profit

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n, fee):
        if n == 0:
            return 0

        ans = self.func(0, 0, fee, n, arr)

        # Return the maximum profit
        return ans

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Best time to buy and sell stock IV.
    """

    # Function to find maximum profit earned using memoization
    def func(self, ind, buy, fee, n, arr, dp):
        # Base case
        if ind == n:
            return 0

        # If the result for this state has
        # already been calculated, return it
        if dp[ind][buy] != -1:
            return dp[ind][buy]

        profit = 0

        # We can buy the stock
        if buy == 0:
            profit = (
                max(0 + self.func(ind + 1, 0, fee, n, arr, dp), (-1)*arr[ind] +
                self.func(ind + 1, 1, fee, n, arr, dp))
            )

        # We can sell the stock
        if buy == 1:
            profit = (
                max(0 + self.func(ind + 1, 1, fee, n, arr, dp), arr[ind]-fee +
                self.func(ind + 1, 0, fee, n, arr, dp))
            )

        # Store the value in dp array and
        # return the calculated profit
        dp[ind][buy] = profit
        return dp[ind][buy]

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n, fee):
        if n == 0:
            return 0

        # Declare a 3D DP table with dimensions
        # (n) x 2 and initialize it with -1
        dp = [[-1 for _ in range(2)] for _ in range(n)]

        ans = self.func(0, 0, fee, n, arr, dp)

        # Return the maximum profit
        return ans

# TC: O(N*2).
# SC: O(N*2).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Best time to buy and sell stock IV.
    """

    # Function to find the maximum profit using tabulation
    def func(self, arr, n, fee):
        # Declaring a 2D DP array of size
        # [n+1][2] initialized to 0
        dp = [[0 for _ in range(2)] for _ in range(n + 1)]

        # Base case: dp array is already
        # initialized to 0, covering the base case.

        # Iterate backwards through the prices array
        for ind in range(n - 1, -1, -1):

            # buy can be 0 (buying) or 1 (selling)
            for buy in range(2):

                # We can buy the stock
                if buy == 0:
                    dp[ind][buy] = max(0 + dp[ind + 1][0],
                                                (-1)*arr[ind] + dp[ind + 1][1])
                # We can sell the stock
                if buy == 1:
                    dp[ind][buy] = (
                        max(0 + dp[ind + 1][1],arr[ind]-fee + dp[ind + 1][0])
                    )

        # The result is stored in dp[0][0] which
        # represents maximum profit after the final transaction.
        return dp[0][0]

    # Function to find the maximum profit
    def stockBuySell(self, arr, n, fee):
        # Return the answer
        return self.func(arr, n, fee)

# TC: O(N*2).
# SC: O(N*2).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Best time to buy and sell stock IV.
    """

    # Function to find our maximum
    # profit using space optimization
    def func(self, arr, n, fee):
        # Declare two 1D arrays to store profit information,
        # one for current state and one for the ahead state.
        ahead = [0, 0]
        cur = [0, 0]

        ahead[0] = ahead[1] = 0

        # Iterate backwards through the prices array
        for ind in range(n - 1, -1, -1):

            # buy can be 0 (buying) or 1 (selling)
            for buy in range(2):

                # We can buy the stock
                if buy == 0:
                    cur[buy] = max(0 + ahead[0], (-1)*arr[ind] + ahead[1])

                # We can sell the stock
                if buy == 1:
                    cur[buy] = max(0 + ahead[1], arr[ind]-fee + ahead[0])

            # Update the ahead state with the
            # current state for the next iteration
            ahead = cur.copy()

        #Return the maximum profit
        return cur[0]

    # Function to find out maximum profit
    def stockBuySell(self, arr, n, fee):
        # Return the answer
        return self.func(arr, n, fee)

# TC: O(N*2).
# SC: O(1).
