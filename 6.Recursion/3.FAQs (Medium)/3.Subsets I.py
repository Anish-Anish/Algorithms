"""
Subsets I

Given an array nums of n integers. Return array of sum of all subsets of the
array nums.

Output can be returned in any order.

Example 1:
    Input: nums = [2, 3]
    Output: [0, 2, 3, 5]
    Explanation:
        When no elements is taken then Sum = 0.
        When only 2 is taken then Sum = 2.
        When only 3 is taken then Sum = 3.
        When element 2 and 3 are taken then sum = 2+3 = 5.

Example 2:
    Input: nums = [5, 2, 1]
    Output: [0, 1, 2, 3, 5, 6, 7, 8]
    Explanation:
        When no elements is taken then Sum = 0.
        When only 5 is taken then Sum = 5.
        When only 2 is taken then Sum = 2.
        When only 1 is taken then Sum = 1.
        When element 2 and 1 are taken then sum = 2+1 = 3.

Constraints:
    1 <= n <= 15
    0 <= nums[i] <= 10^4

Worked example:
    1. For [2, 3], taking 2 leaves two sums: 2 and 5.
    2. Skipping 2 leaves sums 0 and 3. Together they give 0, 2, 3, and 5.

Source: https://takeuforward.org/practice/dsa/subsets-i
"""

# =====================================================
# Solution:
# Approach: Include-or-skip DFS with a running sum.
# Pattern: Carry the aggregate when only each subset's sum is needed.


class Solution:
    """
    Steps:
    - At each index, recurse with and without its value in the sum.
    - When all indices are processed, append the current sum.

    Related: Power Set.
    """

    def subsetSums(self, nums):
        def func(ind, sum, nums, ans):
            # Base case: if index reaches the end of the nums list
            if ind == len(nums):
                # Add the current sum to the ans list
                ans.append(sum)
                return
            # Recursively include the current element in the sum
            func(ind + 1, sum + nums[ind], nums, ans)
            # Recursively exclude the current element from the sum
            func(ind + 1, sum, nums, ans)

        ans = []
        # Start the recursion with index 0 and initial sum 0
        func(0, 0, nums, ans)
        return ans

# TC: O(2^n).
# SC: O(n) stack, excluding output.
