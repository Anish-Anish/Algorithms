"""
Best time to buy and sell stock II

Given an array arr of n integers, where arr[i] represents price of the stock on
the ith day. Determine the maximum profit achievable by buying and selling the
stock any number of times.

Holding at most one share of the stock at any given time is allowed, meaning
buying and selling the stock can be done any number of times, but the stock must
be sold before buying it again. Buying and selling the stock on the same day is
permitted.

Example 1:
    Input: arr = [9, 2, 6, 4, 7, 3]
    Output: 7
    Explanation: Buy on day 2 (price = 2) and sell on day 3 (price = 6), profit
        = 6 - 2 = 4. Then buy on day 4 (price = 4) and sell on day 5 (price =
        7), profit = 7 - 4 = 3. Total profit is 4 + 3 = 7.

Example 2:
    Input: arr = [2, 3, 4, 5, 6]
    Output: 4
    Explanation: Buy on day 1 (price = 2) and sell on day 5 (price = 6), profit
        = 6 - 2 = 4. Total profit is 4.

Constraints:
    1 <= n<= 10^5
    0 <= arr[i] <= 10^4

Worked example:
    1. For [1, 4, 2, 5], take the rise from 1 to 4 for 3.
    2. Buy again at 2 and sell at 5 for 3 more, totaling 6.

Source:
https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock-ii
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

    Related: Best time to buy and sell stock.
    """

    # Function to find the maximum profit earned using recursion
    def func(self, ind, buy, n, arr):
        # Base case
        if ind == n:
            return 0

        profit = 0

        # We can buy the stock
        if buy == 1:
            profit = (
                max(0 + self.func(ind + 1, 1, n, arr), (-1)*arr[ind] +
                self.func(ind + 1, 0, n, arr))
            )

        # We can sell the stock
        if buy == 0:
            profit = (
                max(0 + self.func(ind + 1, 0, n, arr), arr[ind] + self.func(ind
                + 1, 1, n, arr))
            )

        # Return the calculated profit
        return profit

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        if n == 0:
            return 0

        ans = self.func(0, 1, n, arr)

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

    Related: Best time to buy and sell stock.
    """

    # Function to find maximum profit earned using memoization
    def func(self, ind, buy, n, arr, dp):
        # Base case
        if ind == n:
            return 0

        # If the result for this state has
        # already been calculated, return it
        if dp[ind][buy] != -1:
            return dp[ind][buy]

        profit = 0

        # We can buy the stock
        if buy == 1:
            profit = (
                max(0 + self.func(ind + 1, 1, n, arr, dp), (-1)*arr[ind] +
                self.func(ind + 1, 0, n, arr, dp))
            )

        # We can sell the stock
        if buy == 0:
            profit = (
                max(0 + self.func(ind + 1, 0, n, arr, dp), arr[ind] +
                self.func(ind + 1, 1, n, arr, dp))
            )

        # Store the value in dp array and
        # return the calculated profit
        dp[ind][buy] = profit
        return dp[ind][buy]

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        if n == 0:
            return 0
        # Initialize a DP table to memoize results
        dp = [[-1 for _ in range(2)] for _ in range(n)]

        ans = self.func(0, 1, n, arr, dp)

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

    Related: Best time to buy and sell stock.
    """

    # Function to find maximum profit earned using tabulation
    def func(self, arr, n):
        # Create a DP table to memoize results
        dp = [[-1 for _ in range(2)] for _ in range(n + 1)]

        # Base condition
        dp[n][0] = dp[n][1] = 0

        # Loop through the array in reverse order
        for ind in range(n - 1, -1, -1):
            for buy in range(2):
                # We can buy the stock
                if buy == 1:
                    profit = (
                        max(0 + dp[ind + 1][1], (-1)*arr[ind] + dp[ind + 1][0])
                    )

                # We can sell the stock
                if buy == 0:
                    profit = max(0 + dp[ind + 1][0], arr[ind] + dp[ind + 1][1])

                dp[ind][buy] = profit

        # The maximum profit is stored in
        # dp[0][1] after all calculations
        return dp[0][1]

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        # Return the maximum profit
        return self.func(arr, n)

# TC: O(N*2).
# SC: O(N*2).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class SolutionSpaceOptimization:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Best time to buy and sell stock.
    """

    # Function to find maximum profit using space optimization
    def func(self, arr, n):
        # Declare two arrays to store the profits ahead of
        # current position (1 for not holding, 0 for holding)
        ahead = [0, 0]
        cur = [0, 0]

        # Base condition
        ahead[0] = ahead[1] = 0

        # Loop through the array in reverse order
        for ind in range(n - 1, -1, -1):
            for buy in range(2):
                # We can buy the stock
                if buy == 1:
                    profit = max(0 + ahead[1], (-1)*arr[ind] + ahead[0])

                # We can sell the stock
                if buy == 0:
                    profit = max(0 + ahead[0], arr[ind] + ahead[1])

                cur[buy] = profit

            # Update the "ahead" array with the current values
            ahead = cur[:]

        # Maximum profit is stored in cur[1]
        return cur[1]

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        # Return the maximum profit
        return self.func(arr, n)

# TC: O(N*2).
# SC: O(1).

# =====================================================
# Greedy:
# Approach: Optimize buy and sell decisions without a transaction cap.
# Pattern: A state must distinguish holding a share from being free to buy.


class Solution:
    """
    Steps:
    - Initialize a variable profit as 0.
    - Traverse the array from the second day to the last day.
    - For every day, compare the current stock price with the previous day's
      stock price.

    Related: Best time to buy and sell stock.
    """

    # Returns the maximum profit from unlimited valid transactions.
    def stockBuySell(self, arr: list[int], n: int) -> int:
        profit = 0

        # Compare every day with the day before it.
        for day in range(1, n):
            # A rising price creates profit that can be locked in.
            if arr[day] > arr[day - 1]:
                profit += arr[day] - arr[day - 1]

        return profit

# TC: O(n).
# SC: O(1).
