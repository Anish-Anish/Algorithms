"""
Search X in sorted array

Given a sorted array of integers nums with 0-based indexing, find the index of a
specified target integer. If the target is found in the array, return its index.
If the target is not found, return -1.

Example 1:
    Input: nums = [-1,0,3,5,9,12], target = 9
    Output: 4
    Explanation:
        The target integer 9 exists in nums and its index is 4

Example 2:
    Input: nums = [-1,0,3,5,9,12], target = 2
    Output: -1
    Explanation:
        The target integer 2 does not exist in nums so return -1

Constraints:
    1 <= nums.length <= 10^5
    -10^5 < nums[i], target < 10^5
    nums is sorted in ascending order.

Worked example:
    1. Search [1, 3, 5, 7, 9] for 7. Midpoint 5 is too small.
    2. Keep the right half. Its new midpoint is 7 at index 3.

Source: https://takeuforward.org/practice/dsa/search-x-in-sorted-array
"""

# =====================================================
# Iterative Solution:
# Approach: Binary search with an iterative index window.
# Pattern: Sorted order lets one midpoint comparison rule out half.


class SolutionIterative:
    """
    Steps:
    - Compare the midpoint with the target.
    - Move the left or right bound until the target is found or the range is
      empty.

    Related: Search insert position.
    """

    # Function to find the given target in a sorted array
    def search(self, nums, target):
        n = len(nums) # Size of array

        # Pointers to define the search space
        low, high = 0, n - 1

        # Until the search space is not empty
        while low <= high:
            # Find the middle element
            mid = (low + high) // 2

            # If it matches the target
            if nums[mid] == target:
                return mid

            # If the target is greater than middle element
            elif target > nums[mid]:
                low = mid + 1

            # Otherwise
            else:
                high = mid - 1

        # If the target is not found
        return -1

# TC: O(log n).
# SC: O(1).

# =====================================================
# Recursive Solution:
# Approach: Binary search with recursive calls on half the range.
# Pattern: The smaller search is the same problem with tighter bounds.


class Solution:
    """
    Steps:
    - Return -1 for an empty range and return the midpoint on a match.
    - Otherwise recurse into the half where the target can still lie.

    Related: Search insert position.
    """

    # Helper function to find the target in the given range
    def func(self, nums, low, high, target):
        # base case
        if low > high:
            return -1

        # to store the index of target
        mid = low + (high - low)//2

        # If target is found, return the index
        if nums[mid] == target:
            ind = mid

        # Else if nums[mid] > target, search is left space
        elif nums[mid] > target:
            ind = self.func(nums, low, mid-1, target)

        # Else search in right space
        else:
            ind = self.func(nums, mid+1, high, target)

        return ind  # Return the index

    # Function to find the given target in a sorted array
    def search(self, nums, target):
        n = len(nums)

        # Find the target in the whole array
        return self.func(nums, 0, n-1, target)

# TC: O(log n).
# SC: O(log n) stack.
