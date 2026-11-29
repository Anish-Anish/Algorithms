"""
Jump Game II

You are given a 0-indexed array nums of length n representing your maximum jump
capability from each index.

You start at index 0. Each element nums[i] represents the maximum number of
steps you can jump forward from index i.

Your goal is to reach the last index of the array (nums[n - 1]) using the
minimum number of jumps.

Return the minimum number of jumps required to reach the last index.

You can assume that it is always possible to reach the last index.

Example 1:
    Input: nums = [2,3,1,1,4]
    Output: 2
    Explanation:
        Jump from index 0 -> 1 -> 4 (2 jumps).

Example 2:
    Input: nums = [2,3,0,1,4]
    Output: 2
    Explanation:
        Jump from index 0 -> 1 -> 4.

Constraints:
    1 <= nums.length <= 10^4
    0 <= nums[i] <= 1000
    It is guaranteed that you can reach the last index.

Worked example:
    1. For nums = [2, 3, 1, 0, 4], one jump from index 0 covers indices 1 and 2.
    2. From index 1, the next jump can reach index 4. From index 2, it can reach
       only 3.
    3. Choose the range ending at 4. The last index is reached in two jumps.

Source:
https://takeuforward.org/practice/dsa/jump-game-ii
"""

# =====================================================
# Solution:
# Approach: Expand the reachable range for each jump.
# Pattern: Every index reached in the same number of jumps belongs to one layer.


class Solution:
    """
    Steps:
    - Scan the indices reachable with the current jump count and track their
      farthest destination.
    - At the layer boundary, add a jump and extend the boundary to that
      destination.

    Related: Jump Game - I.
    """

    def jump(self, nums):
        # Initialize variables
        jumps = 0
        farthest = 0
        current_end = 0

        # Iterate until second last element
        for i in range(len(nums) - 1):
            # Update farthest reachable index
            farthest = max(farthest, i + nums[i])

            # If reached end of current jump range
            if i == current_end:
                # Increment jumps
                jumps += 1
                # Extend the range
                current_end = farthest

        # Return total jumps needed
        return jumps
