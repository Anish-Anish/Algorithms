"""
Combination Sum II

Given collection of candidate numbers (candidates) and a integer target. Find
all unique combinations in candidates where the sum is equal to the target.
There can only be one usage of each number in the candidates combination and
return the answer in sorted order.

e.g : The combination [1, 1, 2] and [1, 2, 1] are not unique.

Example 1:
    Input: candidates = [2, 1, 2, 7, 6, 1, 5] , target = 8
    Output: [ [1, 1, 6] , [1, 2, 5] , [1, 7] , [2, 6] ]
    Explanation:
        The combinations sum up to target are
        1 + 1 + 6 => 8.
        1 + 2 + 5 => 8.
        1 + 7 => 8.
        2 + 6 => 8.

Example 2:
    Input: candidates = [2, 5, 2, 1, 2] , target = 5
    Output: [ [1, 2, 2] , [5] ]
    Explanation:
        The combinations sum up to target are
        1 + 2 + 2 => 5.
        5 => 5.

Constraints:
    1 <= candidates.length <= 100
    1 <= candidates[i] <= 50
    1 <= target <= 30

Worked example:
    1. For [1, 1, 2, 3] and target 3, one 1 followed by 2 gives [1, 2].
    2. Skipping the entire group of 1s avoids a duplicate; [3] is the other
       match.

Source: https://takeuforward.org/practice/dsa/combination-sum-ii
"""

# =====================================================
# Solution:
# Approach: Sort, recurse once per index, and skip equal values.
# Pattern: Skip equal values together when excluding a candidate.


class Solution:
    """
    Steps:
    - Sort so equal values are adjacent.
    - On a take, advance exactly one position so that index cannot be reused.
    - On a skip, advance past the entire equal-value group.

    Related: Combination Sum.
    """

    def __init__(self):
        self.ans = []

    def func(self, ind, sum, nums, candidates):
        # If the sum is zero, add the current combination to the result
        if sum == 0:
            self.ans.append(nums[:])
            return

        # If the sum is negative or we have exhausted the candidates, return
        if sum < 0 or ind == len(candidates):
            return

        # Include the current candidate
        nums.append(candidates[ind])

        # Recursively call with updated sum and next index
        self.func(ind + 1, sum - candidates[ind], nums, candidates)

        # Backtrack by removing the last added candidate
        nums.pop()

        # Skip duplicates: if not picking the current candidate,
        # ensure the next candidate is different
        for i in range(ind + 1, len(candidates)):
            if candidates[i] != candidates[ind]:
                self.func(i, sum, nums, candidates)
                break

    def combinationSum2(self, candidates, target):
        candidates.sort()  # Sort candidates to handle duplicates
        self.ans = []
        self.func(0, target, [], candidates)
        return self.ans

# TC: O(n log n + n * 2^n) worst case.
# SC: O(n) auxiliary space, excluding output.
