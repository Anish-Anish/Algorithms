"""
Subsets II

Given an integer array nums, which can have duplicate entries, provide the power
set.

Duplicate subsets cannot exist in the solution set. Return the answer in any
sequence.

Example 1:
    Input: nums = [1, 2, 2]
    Output: [ [ ] , [1] , [1, 2] , [1, 2, 2] , [2] , [2, 2] ]

Example 2:
    Input: nums = [1, 2]
    Output: [ [ ], [1] , [2] , [1, 2] ]

Constraints:
    1 <= nums.length <= 10
    -10 <= nums[i] <= 10

Worked example:
    1. In [1, 2, 2], both copies of 2 may appear together as [2, 2].
    2. Skipping the first 2 skips its equal copies too, so [2] is produced once.

Source: https://takeuforward.org/practice/dsa/subsets-ii
"""

# =====================================================
# Solution:
# Approach: Sort, then take or skip an entire equal-value group.
# Pattern: Group duplicates so equivalent choices appear only once.


class Solution:
    """
    Steps:
    - Sort the input to group equal elements.
    - On a take, advance one index; on a skip, jump to the next distinct value.
    - Copy the chosen subset at the end of a branch.

    Related: Combination Sum II.
    """

    def func(self, ind, arr, nums, ans):
        # If index reaches the end of nums
        if ind == len(nums):
            # Add the current subset (arr) to the result
            ans.append(arr.copy())
            return

        # Include the current element in the subset
        arr.append(nums[ind])
        # Recur for the next index
        self.func(ind + 1, arr, nums, ans)
        # Backtrack: remove the current element from the subset
        arr.pop()

        # Skip duplicates and recur for the next unique element
        for j in range(ind + 1, len(nums)):
            if nums[j] != nums[ind]:
                self.func(j, arr, nums, ans)
                return

        # Ensure the function finishes when no more unique elements are left
        self.func(len(nums), arr, nums, ans)

    def subsetsWithDup(self, nums):
        ans = []  # Resulting list of subsets
        arr = []  # Current subset
        nums.sort()  # Sort the array to handle duplicates
        self.func(0, arr, nums, ans)  # Start recursion
        return ans

# TC: O(n log n + n * 2^n) worst case.
# SC: O(n) auxiliary space, excluding output.
