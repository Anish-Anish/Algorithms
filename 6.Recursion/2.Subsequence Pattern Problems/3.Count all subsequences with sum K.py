"""
Count all subsequences with sum K

Given an array nums and an integer k. Return the number of non-empty
subsequences of nums such that the sum of all elements in the subsequence is
equal to k.

Example 1:
    Input: nums = [4, 9, 2, 5, 1] , k = 10
    Output: 2
    Explanation:
        The possible subsets with sum k are [9, 1] , [4, 5, 1].

Example 2:
    Input: nums = [4, 2, 10, 5, 1, 3] , k = 5
    Output: 3
    Explanation:
        The possible subsets with sum k are [4, 1] , [2, 3] , [5].

Constraints:
    1 <= nums.length <= 20
    1 <= nums[i] <= 100
    1 <= k <= 2000

Worked example:
    1. For [1, 2, 1] and k = 2, taking only the middle 2 contributes one match.
    2. Taking the two outer 1s contributes one more, so the count is 2.

Source: https://takeuforward.org/practice/dsa/count-all-subsequences-with-sum-k
"""

# =====================================================
# Solution:
# Approach: Include-or-skip recursion and sum the branch counts.
# Pattern: Counting requires adding both branches, even when one succeeds.


class Solution:
    """
    Steps:
    - Recurse with the item taken and with it skipped.
    - For positive inputs, remaining target zero contributes one match.
    - Discard overshoots and exhausted branches with a positive remainder.

    Related: Check if there exists a subsequence with sum K.
    """

    def func(self, ind, sum, nums):
        # Base case: if sum is 0, one valid subsequence is found
        if sum == 0:
            return 1
        # Base case: if sum is negative or index exceeds array size
        if sum < 0 or ind == len(nums):
            return 0
        # Recurse by including current number or excluding it from the sum
        return (
            self.func(ind + 1, sum - nums[ind], nums)
            + self.func(ind + 1, sum, nums)
        )

    def countSubsequenceWithTargetSum(self, nums, target):
        return self.func(0, target, nums)

# TC: O(2^n).
# SC: O(n) stack.
