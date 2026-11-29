"""
Power Set Bit Manipulation

Given an array of integers nums of unique elements. Return all possible subsets
(power set) of the array.

Do not include the duplicates in the answer.

Example 1:
    Input: nums = [1, 2, 3]
    Output: [ [ ] , [1] , [2] , [1, 2] , [3] , [1, 3] , [2, 3] , [1, 2 ,3] ]

Example 2:
    Input: nums = [1, 2]
    Output: [ [ ] , [1] , [2] , [1, 2] ]

Constraints:
    1 <= nums.length <= 10
    -10 <= nums[i] <= 10

Worked example:
    1. For nums = [4, 9], use bit 0 for 4 and bit 1 for 9.
    2. Masks 00, 01, 10, and 11 give [], [4], [9], and [4, 9], respectively.

Source:
https://takeuforward.org/practice/dsa/power-set-bit-manipulation
"""

# =====================================================
# Solution:
# Approach: Enumerate all subset membership masks.
# Pattern: With n binary include-or-skip decisions, every subset has a mask.


class Solution:
    """
    Steps:
    - Generate the masks from zero through (1 << n) - 1.
    - For each mask, include an element only when its bit is set.

    Related: Check if the i-th bit is Set or Not.
    """

    # Function call to get the
    # Power set of given array
    def powerSet(self, nums):

        # Variable to store size of array
        n = len(nums)

        # To store the answer
        ans = []

        # Variable to store the
        # count of total susbsets
        count = (1 << n)

        # Traverse for every value
        for val in range(count):

            # To store the current subset
            subset = []

            # Traverse on n bits
            for i in range(n):
                if val & (1 << i):
                    subset.append(nums[i])

            # Add the current subset
            # to final answer
            ans.append(subset)

        # Return stored answer
        return ans

# TC: O(2N*N).
# SC: O(2N*N).
