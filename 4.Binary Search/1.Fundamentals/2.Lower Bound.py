"""
Lower Bound

Given a sorted array of nums and an integer x, write a program to find the lower
bound of x.

The lower bound algorithm finds the first and smallest index in a sorted array
where the value at that index is greater than or equal to a given key i.e. x.

If no such index is found, return the size of the array.

Example 1:
    Input: nums= [1,2,2,3], x = 2
    Output: 1
    Explanation:
        Index 1 is the smallest index such that arr[1] >= x.

Example 2:
    Input: nums= [3,5,8,15,19], x = 9
    Output: 3
    Explanation:
        Index 3 is the smallest index such that arr[3] >= x.

Constraints:
    1 <= nums.length <= 10^5
    -10^5 < nums[i], x < 10^5
    nums is sorted in ascending order.

Worked example:
    1. In [1, 2, 2, 4], search for the first value at least 2.
    2. An equal midpoint is a candidate. Keep looking left. The answer is index
       1.

Source: https://takeuforward.org/practice/dsa/lower-bound-
"""

# =====================================================
# Brute:
# Approach: Linear scan for the first value at least x.
# Pattern: A sorted scan can stop at the first qualifying index.


class SolutionBrute:
    """
    Steps:
    - Scan from left to right and return the first index with value >= x.
    - If no index qualifies, return the array length.

    Related: Upper Bound.
    """

    # Function to find the lower bound
    def lowerBound(self, nums, x):
        n = len(nums)
        for i in range(n):
            # Check the condition for
            # the current element
            if nums[i] >= x:
                # If lower bound is found
                return i
        # If lower bound of
        # target is not found
        return n

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search for the first value at least x.
# Pattern: The comparison value >= x changes from false to true once.


class Solution:
    """
    Steps:
    - Save a qualifying midpoint and keep looking to its left.
    - Otherwise move right, with the array length as the fallback.

    Related: Upper Bound.
    """

    # Function to find the lower bound
    def lowerBound(self, nums, x):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        while low <= high:
            mid = (low + high) // 2

            # Check if mid element
            # is a potential answer
            if nums[mid] >= x:
                ans = mid
                # Search left half
                high = mid - 1
            else:
                # Search right half
                low = mid + 1

        return ans

# TC: O(log n).
# SC: O(1).
