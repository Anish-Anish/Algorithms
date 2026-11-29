"""
Check if there exists a subsequence with sum K

Given an array nums and an integer k. Return true if there exist subsequences
such that the sum of all elements in subsequences is equal to k else false.

Example 1:
    Input: nums = [1, 2, 3, 4, 5] , k = 8
    Output: Yes
    Explanation:
        The subsequences like [1, 2, 5] , [1, 3, 4] , [3, 5] sum up to 8.

Example 2:
    Input: nums = [4, 3, 9, 2] , k = 10
    Output: No
    Explanation:
        No subsequence can sum up to 10.

Constraints:
    1 <= nums.length <= 20
    1 <= nums[i] <= 100
    1 <= k <= 2000

Worked example:
    1. For [1, 3, 4] and k = 4, taking 1 leaves a target of 3.
    2. Take the next value 3, which leaves zero. A valid subsequence exists.

Source: TUF A2Z DSA Sheet / Recursion / Subsequence Pattern Problems
"""

# =====================================================
# Solution:
# Approach: Include-or-skip recursion with short-circuit OR.
# Pattern: For existence, stop as soon as one choice sequence fits.


class Solution:
    """
    Steps:
    - Carry the remaining target. Taking an element subtracts its value.
    - Try skipping too, unless taking already works.
    - Stop on zero or when positive input cannot recover from an overshoot.

    Related: Count all subsequences with sum K.
    """

    # This method recursively checks for the subsequence with the given sum
    def solve(self, i, n, arr, k):
        # Base case: if the sum k is 0, a subsequence is found
        if k == 0:
            return True
        # Base case: if k is negative, no valid subsequence can be found
        if k < 0:
            return False
        # Base case: if all elements are processed, check if k is 0
        if i == n:
            return k == 0

        # Recursive call: include the current element in the subsequence
        # or exclude the current element from the subsequence
        return (
            self.solve(i + 1, n, arr, k - arr[i])
            or self.solve(i + 1, n, arr, k)
        )

    # This method initiates the recursive process
    def checkSubsequenceSum(self, nums, target):
        n = len(nums) # Get the length of the input array
        return self.solve(0, n, nums, target) # Start the recursive process

# TC: O(2^n).
# SC: O(n) stack.
