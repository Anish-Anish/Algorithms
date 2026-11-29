"""
Jump Game - I

Given an array of integers nums, each element in the array represents the
maximum jump length at that position. Initially starting at the first index of
the array, determine if it is possible to reach the last index. Return true if
the last index can be reached, otherwise return false.

Example 1:
    Input: [2, 3, 1, 1, 4]
    Output: true
    Explanation: We can simply take Jump of 1 step at each index to reach the
        last index.

Example 2:
    Input: [3, 2, 1, 0, 4]
    Output: false
    Explanation: No matter how you make jumps you will always reach the third
        index (0 base) of the array.
        The maximum jump of index three is 0, So you can never reach the last
        index of array.

Constraints:
    1 <= nums.length <= 10^4
    0 <= nums[i] <= 10^5

Worked example:
    1. For nums = [2, 0, 2, 0, 1], index 0 reaches through index 2.
    2. Index 1 extends nothing. At index 2, the farthest reachable index becomes
       4.
    3. Index 4 is the last index, so return true.

Source:
https://takeuforward.org/practice/dsa/jump-game---i
"""

# =====================================================
# Solution:
# Approach: Track the farthest reachable index in one pass.
# Pattern: A reachable prefix can be tracked by its farthest covered index.


class Solution:
    """
    Steps:
    - If an index lies beyond the current frontier, return false.
    - At reachable indices, extend the frontier to include any longer jump.

    Related: Jump Game II.
    """

    # To determine if last index is reachable
    def canJump(self, nums):
        # Initialize maximum index
        max_index = 0

        # Iterate through each index of the array
        for i in range(len(nums)):
            # If the current index is greater than the
            # maximum reachable index it means we cannot move
            # forward and should return false
            if i > max_index:
                return False

            # Update the maximum index that can be
            # reached by comparing the current maxIndex with the sum
            # of the current index and the maximum jump from that index
            max_index = max(max_index, i + nums[i])

        # If we complete the loop, it means we can reach the last index
        return True

# TC: O(N).
# SC: O(1).
