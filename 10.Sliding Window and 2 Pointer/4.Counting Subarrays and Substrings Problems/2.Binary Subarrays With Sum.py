"""
Binary Subarrays With Sum

Given a binary array nums and an integer goal. Return the number of non-empty
subarrays with a sum goal.

A subarray is a continuous part of the array.

Example 1:
    Input: nums = [1, 1, 0, 1, 0, 0, 1] , goal = 3
    Output: 4
    Explanation: The subarray with sum 3 are
        [1, 1, 0, 1]
        [1, 1, 0, 1, 0]
        [1, 1, 0, 1, 0, 0]
        [1, 0, 1, 0, 0, 1].

Example 2:
    Input: nums = [0, 0, 0, 0, 1] , goal = 0
    Output: 10
    Explanation: Some of the subarray with sum 0 are
        [0]
        [0, 0]
        [0, 0, 0]
        [0, 0, 0, 0]

Constraints:
    1 <= nums.length <= 3*10^4
    0 <= goal <= nums.length
    nums consist of only 0 and 1.

Worked example:
    1. For nums = [1, 0, 1, 1] and goal = 2, nine subarrays have a sum of at
       most 2.
    2. Six subarrays have a sum of at most 1. The difference is 3.
    3. The exact matches use indices 0-2, 1-3, and 2-3.

Source:
https://takeuforward.org/practice/dsa/binary-subarrays-with-sum
"""

from typing import List

# =====================================================
# Solution:
# Approach: Subtract two at-most counts using sliding windows.
# Pattern: Nonnegative values let a sum-bounded window shrink from the left.


class Solution:
    """
    Steps:
    - For each sum bound, shrink whenever the current sum is too large.
    - Add the number of valid suffixes at each end and subtract the bounds goal
      and goal - 1.

    Related: Count number of Nice subarrays.
    """

    # Function to find the number of
    # subarrays with sum equal to `goal`
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        # Calculate the number of subarrays with
        # sum exactly equal to `goal` by using the
        # difference between subarrays with sum less
        # than or equal to `goal` and those with sum
        # less than or equal to `goal-1`
        return (
            self.numSubarraysWithSumLessEqualToGoal(nums, goal)
            - self.numSubarraysWithSumLessEqualToGoal(nums, goal - 1)
        )

    # Helper function to find the number of
    # subarrays with sum less than or equal to `goal`
    def numSubarraysWithSumLessEqualToGoal(
        self, nums: List[int], goal: int
    ) -> int:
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
            sum_val += nums[r]

            # Shrink the window from the left
            # side if the sum exceeds `goal`
            while sum_val > goal:
                sum_val -= nums[l]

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
