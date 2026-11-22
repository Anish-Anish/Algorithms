"""
Search in rotated sorted array-I

Given an integer array nums, sorted in ascending order (with distinct values)
and a target value k. The array is rotated at some pivot point that is unknown.
Find the index at which k is present and if k is not present return -1.

Example 1:
    Input: nums = [4, 5, 6, 7, 0, 1, 2], k = 0
    Output: 4
    Explanation:
        Here, the target is 0. We can see that 0 is present in the given rotated
        sorted array, nums. Thus, we get output as 4, which is the index at
        which 0 is present in the array.

Example 2:
    Input: nums = [4, 5, 6, 7, 0, 1, 2], k = 3
    Output: -1
    Explanation:
        Here, the target is 3. Since 3 is not present in the given rotated
        sorted array. Thus, we get the output as -1.

Constraints:
    1 <= nums.length <= 10^4
    -10^4 <= nums[i] <= 10^4
    All values of nums are unique.
    nums is an ascending array that is possibly rotated.
    -10^4 <= k <= 10^4

Worked example:
    1. In [4, 5, 6, 1, 2, 3], search for 2. The midpoint is 6 and the left half
       is sorted.
    2. 2 is outside [4, 6], so search the right half. The hit is at index 4.

Source: https://takeuforward.org/practice/dsa/search-in-rotated-sorted-array-i
"""

# =====================================================
# Linear Search:
# Approach: Linear scan for the target value.
# Pattern: A full scan does not depend on locating the rotation point.


class SolutionLinearSearch:
    """
    Steps:
    - Compare each value with the target in index order.
    - Return its index if found, or -1 at the end.

    Related: Search in rotated sorted array-II.
    """

    # Function to search for the target element in the array
    def search(self, nums, target):
        # Get the size of the array
        n = len(nums)

        # Loop through the array to find the target element
        for i in range(n):
            # Check if the current element is the target
            if nums[i] == target:
                # Return the index if the target is found
                return i

        # Return -1 if the target is not found
        return -1

# TC: O(n).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Identify the sorted half at each midpoint.
# Pattern: A rotated distinct array still has one sorted half to test.


class Solution:
    """
    Steps:
    - Check the midpoint for an exact hit.
    - Identify the sorted half, test its value range, and keep the relevant
      half.

    Related: Search in rotated sorted array-II.
    """

    # Function to search for the target element in a rotated sorted array
    def search(self, nums, target):
        low, high = 0, len(nums) - 1

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # Check if mid points to the target
            if nums[mid] == target:
                return mid

            # Check if the left part is sorted
            if nums[low] <= nums[mid]:
                if nums[low] <= target <= nums[mid]:
                    # Target exists in the left sorted part
                    high = mid - 1
                else:
                    # Target does not exist in the left sorted part
                    low = mid + 1
            else:
                # Check if the right part is sorted
                if nums[mid] <= target <= nums[high]:
                    # Target exists in the right sorted part
                    low = mid + 1
                else:
                    # Target does not exist in the right sorted part
                    high = mid - 1

        # If target is not found
        return -1

# TC: O(log n).
# SC: O(1).
