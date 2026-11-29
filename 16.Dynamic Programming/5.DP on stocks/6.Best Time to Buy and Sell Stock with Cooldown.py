"""
Best Time to Buy and Sell Stock with Cooldown

You are given an integer array prices where prices[i] is the price of a stock on
the iᵗʰ day.

You may complete any number of transactions (buy one share and sell one share of
the stock multiple times) subject to these rules:

After you sell a share, you cannot buy on the very next day (i.e. there is a
one-day cooldown).

You may not hold more than one share at a time; that is, you must sell before
you buy again.

Return the maximum profit you can achieve.

Example 1:
    Input: prices = [1,2,3,0,2]
    Output: 3
    Explanation: transactions = [buy, sell, cooldown, buy, sell]

Example 2:
    Input: prices = [1]
    Output: 0
    Explanation: Only one day — no transaction is possible.

Constraints:
    1 <= prices.length <= 5000
    0 <= prices[i] <= 1000

Worked example:
    1. For [1, 2, 3, 0, 2], buy at 1 and sell at 2.
    2. Cool down on the day priced 3, then buy at 0 and sell at 2. Profit is 3.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Dynamic Programming / DP on stocks
"""

# =====================================================
# Brute Force:
# Approach: Skip the day after each sale when computing the next buy state.
# Pattern: The cooldown changes the next day on which a transaction can start.


class SolutionBruteForce:
    """
    Steps:
    - Define a recursive function with parameters: current day index and a
      boolean indicating whether we are holding a stock.
    - Base case: if the day index exceeds the last day, return 0 profit.
    - If holding a stock, we have two options.

    Related: Best time to buy and sell stock with transaction fees.
    """

    def maxProfit(self, prices):
        n = len(prices)
        # Initialize DP table: dp[day][holding]
        dp = [[-1] * 2 for _ in range(n)]

        def solve(day, holding):
            # Base case: beyond last day, profit is 0
            if day >= n:
                return 0

            if dp[day][holding] != -1:
                return dp[day][holding]

            if holding:
                # Option 1: Sell today, cooldown next day
                sell = prices[day] + solve(day + 2, 0)
                # Option 2: Do nothing
                hold = solve(day + 1, 1)
                profit = max(sell, hold)
            else:
                # Option 1: Buy today
                buy = -prices[day] + solve(day + 1, 1)
                # Option 2: Do nothing
                idle = solve(day + 1, 0)
                profit = max(buy, idle)

            dp[day][holding] = profit
            return profit

        return solve(0, 0)

# TC: O(n * 2).
# SC: O(n * 2).

# =====================================================
# Better:
# Approach: Skip the day after each sale when computing the next buy state.
# Pattern: The cooldown changes the next day on which a transaction can start.


class SolutionBetter:
    """
    Steps:
    - Initialize a 2D DP array of size [n][2], where dp[i][0] is max profit on
      day i without holding stock, dp[i][1] is max profit holding stock.
    - Iterate from the last day to the first day.
    - If holding a stock, choose maximum of selling today (add price and skip
      next day) or continuing to hold.

    Related: Best time to buy and sell stock with transaction fees.
    """

    # Function to compute maximum profit using tabulation
    def maxProfit(self, prices):
        n = len(prices)
        # DP table: dp[i][0] = max profit on day i not holding
        # dp[i][1] = max profit on day i holding
        dp = [[0, 0] for _ in range(n + 2)]

        # Iterate from last day to first day
        for day in range(n - 1, -1, -1):
            # If holding stock
            dp[day][1] = max(prices[day] + dp[day + 2][0], dp[day + 1][1])
            # If not holding stock
            dp[day][0] = max(-prices[day] + dp[day + 1][1], dp[day + 1][0])

        # Return maximum profit starting from day 0 without holding
        return dp[0][0]

# TC: O(n*2).
# SC: O(n*2).

# =====================================================
# Optimal:
# Approach: Skip the day after each sale when computing the next buy state.
# Pattern: The cooldown changes the next day on which a transaction can start.


class Solution:
    """
    Steps:
    - Initialize variables to keep track of profits for the next day and the day
      after for both holding and not holding states, since the cooldown only
      affects the next day.
    - Iterate backward from the last day to the first day. For each day,
      calculate the profit if we are holding a stock and if we are not holding a
      stock.
    - For the holding state, we can either sell the stock (and add the profit
      from two days later due to cooldown) or skip (and keep the profit from the
      next day).

    Related: Best time to buy and sell stock with transaction fees.
    """

    # Function to calculate maximum profit with cooldown
    def maxProfit(self, prices):
        # Number of days
        n = len(prices)
        # Edge case: empty prices
        if n == 0:
            return 0

        # Initialize state: holding a stock
        hold = -prices[0]
        # Initialize state: just sold
        sold = 0
        # Initialize state: rest / cooldown
        rest = 0

        # Loop through each day
        for i in range(1, n):
            # Store previous states
            prev_hold = hold
            prev_sold = sold
            prev_rest = rest

            # Update hold: keep holding or buy today
            hold = max(prev_hold, prev_rest - prices[i])
            # Update sold: sell today
            sold = prev_hold + prices[i]
            # Update rest: cooldown or idle
            rest = max(prev_rest, prev_sold)

        # Return maximum profit on last day
        return max(sold, rest)

# TC: O(n).
# SC: O(1).
