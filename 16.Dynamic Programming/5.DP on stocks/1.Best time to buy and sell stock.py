"""
Best time to buy and sell stock

Given an array arr of n integers, where arr[i] represents price of the stock on
the ith day. Determine the maximum profit achievable by buying and selling the
stock at most once.

The stock should be purchased before selling it, and both actions cannot occur
on the same day.

Example 1:
    Input: arr = [10, 7, 5, 8, 11, 9]
    Output: 6
    Explanation: Buy on day 3 (price = 5) and sell on day 5 (price = 11), profit
        = 11 - 5 = 6.

Example 2:
    Input: arr = [5, 4, 3, 2, 1]
    Output: 0
    Explanation: In this case, no transactions are made. Therefore, the maximum
        profit remains 0.

Constraints:
    1 <= n<= 10^5
    0 <= arr[i] <= 10^6

Worked example:
    1. For prices [5, 1, 4], keep 1 as the lowest price before the last day.
    2. Buying at 1 and selling at 4 yields profit 3.

Source:
https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock
"""

# =====================================================
# Solution:
# Approach: Track the lowest preceding price and the best sale profit.
# Pattern: For any sale day, the cheapest earlier purchase gives its best.


class Solution:
    """
    Steps:
    - Initialize a variable ‘maxProfit’ to 0 and declare another variable ‘mini’
      which we will use to keep track of the buying price (minimum price from
      day 0 to current day) for selling the stock.
    - Traverse the array from index 1 to n-1. We started at index 1 because
      buying and selling the stock on the 0th day will give us a profit of 0,
      which we have initialized our maxProfit as already.
    - Before going to the next iteration, check if the current price (Arr[i]) is
      less than the mini value, and assign it as the new 'mini' value. In this
      way, we keep track of the buying price in a single iteration itself.

    Related: Best time to buy and sell stock II.
    """

    # Function to calculate the maximum profit earned
    def stockBuySell(self, arr, n):
        maxProfit = 0
        # Initialize mini to the first element of arr
        mini = arr[0]

        # Traverse through the array
        for i in range(1, n):
            # Calculate current profit
            curProfit = arr[i] - mini

            # Update maxProfit if curProfit is larger
            maxProfit = max(maxProfit, curProfit)

            # Update mini to minimum value encountered so far
            mini = min(mini, arr[i])

        # Return the maximum profit
        return maxProfit

# TC: O(N).
# SC: O(1).
