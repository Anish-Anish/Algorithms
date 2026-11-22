"""
Floor and Ceil in Sorted Array

Given a sorted array nums and an integer x. Find the floor and ceil of x in
nums. The floor of x is the largest element in the array which is smaller than
or equal to x. The ceiling of x is the smallest element in the array greater
than or equal to x. If no floor or ceil exists, output -1.

Example 1:
    Input: nums =[3, 4, 4, 7, 8, 10], x= 5
    Output: 4 7
    Explanation:
        The floor of 5 in the array is 4, and the ceiling of 5 in the array is
        7.

Example 2:
    Input: nums =[3, 4, 4, 7, 8, 10], x= 8
    Output: 8 8
    Explanation:
        The floor of 8 in the array is 8, and the ceiling of 8 in the array is
        also 8.

Constraints:
    1 <= nums.length <= 10^5
    0 < nums[i], x < 10^5
    nums is sorted in ascending order.

Worked example:
    1. For [1, 3, 7] and x = 5, a floor search keeps 3 and a ceiling search
       keeps 7.
    2. The result is [3, 7].

Source: https://takeuforward.org/practice/dsa/floor-and-ceil-in-sorted-array
"""

# =====================================================
# Solution:
# Approach: Two binary searches for the floor and ceiling values.
# Pattern: The target brackets two boundaries in a sorted array.


class Solution:
    """
    Steps:
    - For the floor, keep the largest seen value <= x and search right.
    - For the ceiling, keep the smallest seen value >= x and search left.

    Related: Lower Bound.
    """

    def findFloor(self, nums, n, x):
        low, high = 0, n - 1
        ans = -1

        # Perform binary search to find the floor value
        while low <= high:
            mid = (low + high) // 2

            # Check if mid element lesser than
            # or equal to x, if it is update ans
            # and eliminate the left half
            if nums[mid] <= x:
                ans = nums[mid]
                low = mid + 1
            else:
                high = mid - 1
        return ans

    def findCeil(self, nums, n, x):
        low, high = 0, n - 1
        ans = -1

        # Perform binary search to find the ceil value
        while low <= high:
            mid = (low + high) // 2

            # Check if mid element greater than
            # or equal to x, if it is update ans
            # and eliminate the right half
            if nums[mid] >= x:
                ans = nums[mid]
                high = mid - 1
            else:
                low = mid + 1
        return ans

    # Function to find both floor and ceil of x
    def getFloorAndCeil(self, nums, x):
        n = len(nums)

        # Function call to find the floor
        # value using helper functions
        floor = self.findFloor(nums, n, x)

        # Function call to find the ceil
        # value using helper functions
        ceil = self.findCeil(nums, n, x)

        return [floor, ceil]

# TC: O(log n).
# SC: O(1).
