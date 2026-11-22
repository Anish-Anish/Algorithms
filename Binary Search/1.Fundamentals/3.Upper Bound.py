"""
Upper Bound

Given a sorted array of nums and an integer x, write a program to find the upper
bound of x.

The upper bound of x is defined as the smallest index i such that nums[i] > x.

If no such index is found, return the size of the array.

Example 1:
    Input: n= 4, nums = [1,2,2,3], x = 2
    Output: 3
    Explanation:
        Index 3 is the smallest index such that arr[3] > x.

Example 2:
    Input: n = 5, nums = [3,5,8,15,19], x = 9
    Output: 3
    Explanation:
        Index 3 is the smallest index such that arr[3] > x.

Constraints:
    1 <= nums.length <= 10^5
    -10^5 < nums[i], x < 10^5
    nums is sorted in ascending order.

Worked example:
    1. In [1, 2, 2, 4], search for the first value above 2.
    2. Both 2s fail the strict check; index 3, holding 4, is the upper bound.

Source: https://takeuforward.org/practice/dsa/upper-bound
"""

# =====================================================
# Brute:
# Approach: Linear scan for the first value greater than x.
# Pattern: Strict comparison skips values equal to the target.


class SolutionBrute:
    """
    Steps:
    - Return the index of the first value above x.
    - Return the array length when no value is greater.

    Related: Lower Bound.
    """

    # Function to find the upper bound
    def upperBound(self, nums, x):
        n = len(nums)
        # Iterate over each element
        for i in range(n):
            # Return the index if the
            # element is greater than x
            if nums[i] > x:
                return i
        # If no element is greater
        # than x, return n
        return n

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search for the first value greater than x.
# Pattern: All values equal to x belong to the discarded left side.


class Solution:
    """
    Steps:
    - When a midpoint exceeds x, save it and search farther left.
    - Otherwise move right. Use the array length if none qualifies.

    Related: Lower Bound.
    """

    # Function to find the upper bound
    def upperBound(self, nums, x):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        # Binary search to find the upper bound
        while low <= high:
            # Calculate mid index
            mid = (low + high) // 2

            # Update ans if current
            # element is greater than x
            if nums[mid] > x:
                ans = mid
                high = mid - 1
            else:
                # Otherwise, move to the right half
                low = mid + 1

        return ans

# TC: O(log n).
# SC: O(1).
