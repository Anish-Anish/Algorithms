"""
Koko eating bananas

A monkey is given n piles of bananas, where the 'ith' pile has nums[i] bananas.
An integer h represents the total time in hours to eat all the bananas.

Each hour, the monkey chooses a non-empty pile of bananas and eats k bananas. If
the pile contains fewer than k bananas, the monkey eats all the bananas in that
pile and does not consume any more bananas in that hour.

Determine the minimum number of bananas the monkey must eat per hour to finish
all the bananas within h hours.

Example 1:
    Input: n = 4, nums = [7, 15, 6, 3], h = 8
    Output: 5
    Explanation:
        If Koko eats 5 bananas/hr, he will take 2, 3, 2, and 1 hour to eat the
        piles accordingly. So, he will take 8 hours to complete all the piles.

Example 2:
    Input: n = 5, nums = [25, 12, 8, 14, 19], h = 5
    Output: 25
    Explanation:
        If Koko eats 25 bananas/hr, he will take 1, 1, 1, 1, and 1 hour to eat
        the piles accordingly. So, he will take 5 hours to complete all the
        piles.

Constraints:
    1 <= n <= 10^4
    n <= h <= 10^9
    1 <= nums[i] <= 10^9

Worked example:
    1. For piles [3, 6, 7, 11] and h = 8, rate 3 takes 1 + 2 + 3 + 4 = 10 hours.
    2. Rate 4 takes 1 + 2 + 2 + 3 = 8 hours, so the minimum rate is 4.

Source: https://takeuforward.org/practice/dsa/koko-eating-bananas
"""

import math

# =====================================================
# Linear Search:
# Approach: Try eating rates and total the hours per pile.
# Pattern: Small pile sizes permit trying rates from slowest to fastest.


class SolutionLinearSearch:
    """
    Steps:
    - For each rate, compute the hours by rounding each pile up separately.
    - Stop at the first rate that meets the hour limit.

    Related: Find the smallest divisor.
    """

    # Helper function to find the maximum element in the list
    def findMax(self, v):
        maxi = float('-inf')
        n = len(v)

        # Find the maximum element
        for i in range(n):
            maxi = max(maxi, v[i])
        return maxi

    # Helper function to calculate total hours
    # required at given hourly rate
    def calculateTotalHours(self, v, hourly):
        totalH = 0
        n = len(v)

        # Calculate total hours required
        for i in range(n):
            totalH += math.ceil(v[i] / hourly)
        return totalH

    # Function to find the minimum rate to eat bananas
    def minimumRateToEatBananas(self, nums, h):
        # Find the maximum number of bananas
        maxi = self.findMax(nums)

        # Find the minimum value of k
        # that satisfies the condition
        for i in range(1, maxi + 1):
            reqTime = self.calculateTotalHours(nums, i)
            if reqTime <= h:
                return i

        # Dummy return statement (should
        # not be reached in valid cases)
        return maxi

# TC: O(n * max(nums)).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Binary search on eating rate using total hours.
# Pattern: Faster rates never take more hours, so find the first feasible rate.


class Solution:
    """
    Steps:
    - Measure hours for the middle rate using ceiling division for each pile.
    - If feasible, keep it and try slower rates; otherwise try faster rates.

    Related: Find the smallest divisor.
    """

    # Helper function to find the
    # maximum element in the array
    def findMax(self, nums):
        maxi = float('-inf')
        n = len(nums)

        # Find the maximum element
        for i in range(n):
            maxi = max(maxi, nums[i])
        return maxi

    # Function to calculate total hours
    # required at given hourly rate
    def calculateTotalHours(self, nums, hourly):
        totalH = 0
        n = len(nums)

        # Calculate total hours required
        for i in range(n):
            totalH += math.ceil(nums[i] / hourly)
        return totalH

    # Function to find the
    # minimum rate to eat bananas
    def minimumRateToEatBananas(self, nums, h):
        # Initialize binary search bounds
        low, high = 1, self.findMax(nums)

        # Apply binary search
        while low <= high:
            mid = (low + high) // 2
            totalH = self.calculateTotalHours(nums, mid)
            if totalH <= h:
                high = mid - 1
            else:
                low = mid + 1
        return low

# TC: O(n log(max(nums) + 1)).
# SC: O(1).
