"""
Count number of Nice subarrays

Given an array nums and an integer k. An array is called nice if and only if it
contains k odd numbers. Find the number of nice subarrays in the given array
nums.

A subarray is continuous part of the array.

Example 1:
    Input: nums = [1, 1, 2, 1, 1] , k = 3
    Output: 2
    Explanation: The subarrays with three odd numbers are
        [1, 1, 2, 1]
        [1, 2, 1, 1]

Example 2:
    Input: nums = [4, 8, 2] , k = 1
    Output: 0
    Explanation: The array does not contain any odd number.

Constraints:
    1 <= nums.length <= 5*10^4
    1 <= nums[i] <= 10^5
    1 <= k <= nums.length

Worked example:
    1. For [2, 1, 2, 1, 2] and k = 2, the odd values are at indices 1 and 3.
    2. A valid subarray starts at index 0 or 1 and ends at index 3 or 4.
    3. Both start choices work with both end choices, giving 4.

Source:
https://takeuforward.org/practice/dsa/count-number-of-nice-subarrays
"""

from typing import List

# =====================================================
# Solution:
# Approach: Count odd values with parity and subtract two at-most counts.
# Pattern: Replace each value by its parity to count odds as a binary sum.


class Solution:
    """
    Steps:
    - Increment the window sum for an odd element and shrink if above the bound.
    - Subtract the count for at most k - 1 odds from the count for at most k.

    Related: Binary Subarrays With Sum.
    """

    # Function to find the number of
    # nice subarrays with k odd numbers`
    def numberOfOddSubarrays(self, nums: List[int], k: int) -> int:
        # Calculate the number of subarrays with
        # sum exactly equal to `k` by using the
        # difference between subarrays with sum less
        # than or equal to `k` and those with sum
        # less than or equal to `k-1`
        return self.helper(nums, k) - self.helper(nums, k - 1)

    # Helper function to find the number of
    # subarrays with sum less than or equal to `goal`
    def helper(self, nums: List[int], goal: int) -> int:
        # If goal is negative, there
        # can't be any valid subarray sum
        if goal < 0:
            return 0

        # Pointers to maintain the current window
        l, r = 0, 0

        # Variable to track the current
        # sum of elements in the window
        sum_val = 0

        # Variable to count the number of subarrays
        count = 0

        # Iterate through the array
        while r < len(nums):
            sum_val += nums[r] % 2

            # Shrink the window from the left
            # side if the sum exceeds `goal`
            while sum_val > goal:
                sum_val -= nums[l] % 2

                # Move the left pointer `l` forward
                l += 1

            # Count all subarrays ending at
            # `r` that satisfy the sum condition
            count += (r - l + 1)

            # Move the right pointer `r` forward
            r += 1

        # Return the total count of subarrays
        return count

# TC: O(2*2N).
# SC: O(1).
