"""
Best time to buy and sell stock III

Given an array, arr, of n integers, where arr[i] represents the price of the
stock on an ith day, determine the maximum profit achievable by completing at
most two transactions in total.

Holding at most one share of the stock at any time is allowed, meaning buying
and selling the stock twice is permitted, but the stock must be sold before
buying it again. Buying and selling the stock on the same day is allowed.

Example 1:
    Input: arr = [4, 2, 7, 1, 11, 5]
    Output: 15
    Explanation: Buy on day 2 (price = 2) and sell on day 3 (price = 7), profit
        = 7 - 2 = 5. Then buy on day 4 (price = 1) and sell on day 5 (price =
        11), profit = 11 - 1 = 10. Total profit is 5 + 10 = 15.

Example 2:
    Input: arr = [1, 3, 2, 8, 4, 9]
    Output: 12
    Explanation: Buy on day 1 (price = 1) and sell on day 4 (price = 8), profit
        = 8 - 1 = 7. Then buy on day 5 (price = 4) and sell on day 6 (price =
        9), profit = 9 - 4 = 5. Total profit is 7 + 5 = 12.

Constraints:
    1 <= n<= 10^5
    0 <= arr[i] <= 10^6

Worked example:
    1. For [1, 4, 2, 5, 1, 3], take the rises from 1 to 4 and from 2 to 5.
    2. The two gains add to 6, and the last rise cannot be added as a third
       sale.

Source:
https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock-iii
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

    Related: Best time to buy and sell stock II.
    """

    # Function to find the maximum profit earned using recursion
    def func(self, ind, buy, cap, n, arr):
        # Base case
        if(ind == n or cap == 0):
            return 0

        profit = 0

        # We can buy the stock
        if buy == 0:
            profit = (
                max(0 + self.func(ind + 1, 0, cap, n, arr), (-1)*arr[ind] +
                self.func(ind + 1, 1, cap, n, arr))
            )

        # We can sell the stock
        if buy == 1:
            profit = (
                max(0 + self.func(ind + 1, 1, cap, n, arr), arr[ind] +
                self.func(ind + 1, 0, cap-1, n, arr))
            )

        # Return the calculated profit
        return profit

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        if n == 0:
            return 0

        ans = self.func(0, 0, 2, n, arr)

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

    Related: Best time to buy and sell stock II.
    """

    # Function to find maximum profit earned using memoization
    def func(self, ind, buy, cap, n, arr, dp):
        # Base case
        if ind == n or cap == 0:
            return 0

        # If the result for this state has
        # already been calculated, return it
        if dp[ind][buy][cap] != -1:
            return dp[ind][buy][cap]

        profit = 0

        # We can buy the stock
        if buy == 0:
            profit = (
                max(0 + self.func(ind + 1, 0, cap, n, arr, dp), (-1)*arr[ind] +
                self.func(ind + 1, 1, cap, n, arr, dp))
            )

        # We can sell the stock
        if buy == 1:
            profit = (
                max(0 + self.func(ind + 1, 1, cap, n, arr, dp), arr[ind] +
                self.func(ind + 1, 0, cap-1, n, arr, dp))
            )

        # Store the value in dp array and
        # return the calculated profit
        dp[ind][buy][cap] = profit
        return dp[ind][buy][cap]

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        if n == 0:
            return 0

        # Declare a 3D DP table with dimensions
        # (n) x 2 x 3 and initialize it with -1
        dp = [[[-1 for _ in range(3)] for _ in range(2)] for _ in range(n)]

        ans = self.func(0, 0, 2, n, arr, dp)

        # Return the maximum profit
        return ans

# TC: O(N*2*3).
# SC: O(N*2*3).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Best time to buy and sell stock II.
    """

    # Function to find the maximum profit using tabulation
    def func(self, arr, n):
        # Declaring a 3D DP array of size
        # [n+1][2][3] initialized to 0
        dp = [[[0 for _ in range(3)] for _ in range(2)] for _ in range(n + 1)]

        # Base case: dp array is already
        # initialized to 0, covering the base case.

        # Iterate backwards through the prices array
        for ind in range(n - 1, -1, -1):

            # buy can be 0 (buying) or 1 (selling)
            for buy in range(2):

                # cap represents the number of
                # transactions completed (can be 1 or 2)
                for cap in range(1, 3):
                    # We can buy the stock
                    if buy == 0:
                        dp[ind][buy][cap] = max(0 + dp[ind + 1][0][cap],
                                                (
                                                    (-1)*arr[ind] + dp[ind +
                                                    1][1][cap])
                                                )
                    # We can sell the stock
                    if buy == 1:
                        dp[ind][buy][cap] = max(0 + dp[ind + 1][1][cap],
                                                (
                                                    arr[ind] + dp[ind +
                                                    1][0][cap - 1])
                                                )

        # The result is stored in dp[0][0][2] which
        # represents maximum profit after the final transaction.
        return dp[0][0][2]

    # Function to find the maximum profit
    def stockBuySell(self, arr, n):
        # Return the answer
        return self.func(arr, n)

# TC: O(N*2*3).
# SC: O(N*2*3).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Best time to buy and sell stock II.
    """

    # Function to find our maximum
    # profit using space optimization
    def func(self, arr, n):
        # Create two 2D arrays to store profit information,
        # one for current state and one for the ahead state.
        ahead = [[0] * 3 for _ in range(2)]
        cur = [[0] * 3 for _ in range(2)]

        # Iterate backwards through the prices array
        for ind in range(n - 1, -1, -1):

            # buy can be 0 (buying) or 1 (selling)
            for buy in range(2):

                # cap represents the number of
                # transactions completed (can be 1 or 2)
                for cap in range(1, 3):
                    # We can buy the stock
                    if buy == 0:
                        cur[buy][cap] = max(0 + ahead[0][cap],
                                            -arr[ind] + ahead[1][cap])
                    # We can sell the stock
                    if buy == 1:
                        cur[buy][cap] = max(0 + ahead[1][cap],
                                            arr[ind] + ahead[0][cap - 1])
            # Update the ahead state with the
            # current state for the next iteration
            ahead = [row[:] for row in cur]

        # Return the maximum profit after completing
        # 2 transactions starting from index 0
        return ahead[0][2]

    # Function to find out maximum profit
    def stockBuySell(self, arr, n):
        # Return the answer
        return self.func(arr, n)

# TC: O(N*2*3).
# SC: O(1).
