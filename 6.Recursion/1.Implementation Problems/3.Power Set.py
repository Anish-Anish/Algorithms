"""
Power Set

Given an array of integers nums of unique elements. Return all possible subsets
(power set) of the array.

Do not include the duplicates in the answer.

Example 1:
    Input: nums = [1, 2, 3]
    Output: [ [ ] , [1] , [2] , [1, 2] , [3] , [1, 3] , [2, 3] , [1, 2 ,3] ]

Example 2:
    Input: nums = [1, 2]
    Output: [ [ ] , [1] , [2] , [1,2] ]

Constraints:
    1 <= nums.length <= 10
    -10 <= nums[i] <= 10

Worked example:
    1. For nums = [1, 2], choosing 1 leads to [1, 2] and [1].
    2. Skipping 1 leads to [2] and []. These are all four subsets.

Source: https://takeuforward.org/practice/dsa/power-set
"""

# =====================================================
# Solution:
# Approach: Include-or-skip backtracking over the array.
# Pattern: Two independent choices at each index enumerate every subset.


class Solution:
    """
    Steps:
    - At each index, recurse without its value first.
    - Then append the value, recurse, and undo that choice.
    - Save a copy of the subset when all positions have been processed.

    Related: Subsets I.
    """

    def backtrack(self, index, n, nums, current, ans):
        # Base case: if the index reaches the length of the array,
        # add the current subset to the answer list
        if index == n:
            ans.append(current[:])  # Add a copy of the current list
            return

        # Recursive case: Exclude the current element and move to the next
        # element
        self.backtrack(index + 1, n, nums, current, ans)

        # Include the current element in the subset and move to the next element
        current.append(nums[index])
        self.backtrack(index + 1, n, nums, current, ans)

        # Backtrack: remove the last added element to explore other subsets
        current.pop()

    def powerSet(self, nums):
        ans = []  # List to store all subsets
        current = []  # Temporary list to store the current subset
        # Start the recursive process
        self.backtrack(0, len(nums), nums, current, ans)
        return ans  # Return the list of all subsets

# TC: O(n * 2^n).
# SC: O(n) auxiliary space, excluding output.
