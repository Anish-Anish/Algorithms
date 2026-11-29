"""
Fractional Knapsack

You have n items; the i-th item has value val[i] and weight wt[i].

A knapsack can carry at most capacity units of weight.

You may take any fraction of an item (i.e. split items).

Return the maximum total value that can be placed in the knapsack, rounded to
exactly 6 decimal places.

Example 1:
    Input: val = [60,100,120], wt = [10,20,30], capacity = 50
    Output: 240.000000
    Explanation:
        • Take item 0 (w=10, v=60)
        • Take item 1 (w=20, v=100)
        • Take 2⁄3 of item 2 (w=20, v=80)
        Total value = 60 + 100 + 80 = 240

Example 2:
    Input: val = [60,100], wt = [10,20], capacity = 50
    Output: 160.000000
    Explanation: Both items fit entirely (total weight 30 <= 50).

Constraints:
    1 <= n = val.length = wt.length <= 10^5
    1 <= capacity <= 10^9
    1 <= val[i], wt[i] <= 10 000

Worked example:
    1. For values [20, 30, 36], weights [2, 5, 9], and capacity 6, the densities
       are 10, 6, and 4.
    2. Take the first item for value 20. Use the remaining weight 4 on four
       fifths of the second item.
    3. That fraction gives value 24, so the total is 44.000000.

Source:
https://takeuforward.org/practice/dsa/fractional-knapsack
"""

# =====================================================
# Solution:
# Approach: Sort by value per unit of weight.
# Pattern: With divisible items, take the highest-value weight units first.


class Solution:
    """
    Steps:
    - Compute and sort the item densities in descending order.
    - Take each item whole while it fits, then take the fraction that fills the
      remaining capacity.

    Related: Job sequencing Problem.
    """

    def fractionalKnapsack(self, val, wt, cap):
        # Create list of (ratio, index)
        ratio = [(val[i] / wt[i], i) for i in range(len(val))]

        # Sort by ratio descending
        ratio.sort(reverse=True)

        total_value = 0.0
        for r, i in ratio:
            if wt[i] <= cap:
                total_value += val[i]
                cap -= wt[i]
            else:
                total_value += val[i] * (cap / wt[i])
                break

        return round(total_value, 6)

# TC: O(n log n).
# SC: O(n).
