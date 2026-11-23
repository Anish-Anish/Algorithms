"""
Find out how many times the array is rotated

Given an integer array nums of size n, sorted in ascending order with distinct
values. The array has been right rotated an unknown number of times, between 0
and n-1 (including). Determine the number of rotations performed on the array.

Example 1:
    Input: nums = [4, 5, 6, 7, 0, 1, 2, 3]
    Output: 4
    Explanation:
        The original array should be [0, 1, 2, 3, 4, 5, 6, 7]. So, we can notice
        that the array has been rotated 4 times.

Example 2:
    Input: nums = [3, 4, 5, 1, 2]
    Output: 3
    Explanation:
        The original array should be [1, 2, 3, 4, 5]. So, we can notice that the
        array has been rotated 3 times.

Constraints:
    n == nums.length
    1 <= n <= 10^4
    -10^4 <= nums[i] <= 10^4
    All the integers of nums are unique.

Worked example:
    1. In [4, 5, 1, 2, 3], the sorted order restarts at value 1.
    2. Its index is 2, which is also the number of right rotations.

Source: TUF A2Z DSA Sheet / Binary Search / Logic Building
"""

# =====================================================
# Brute:
# Approach: Scan to find the index of the minimum.
# Pattern: The rotation count equals the index where the sorted order restarts.


class SolutionBrute:
    """
    Steps:
    - Track the smallest seen value and its index as you scan.
    - Return the index, including zero when the array is unrotated.

    Related: Find minimum in Rotated Sorted Array.
    """

    # Function to find the number of
    # rotations in a rotated sorted array
    def findKRotation(self, nums):
        # Get the size of the array
        n = len(nums)

        # Initialize variables to store
        # minimum value and its index
        ans = float('inf')
        index = -1

        # Iterate through the array to
        # find the smallest element
        for i in range(n):
            if nums[i] < ans:
                ans = nums[i]
                index = i
        # Return the index of smallest element
        return index

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search for the minimum's index.
# Pattern: Use sorted halves to find the rotation pivot without a full scan.


class Solution:
    """
    Steps:
    - Use each sorted segment's first value as a minimum candidate.
    - Save its index if it improves the minimum, then check the remaining range.

    Related: Find minimum in Rotated Sorted Array.
    """

    # Function to find the number of
    # rotations in a rotated sorted array
    def findKRotation(self, nums):
        low, high = 0, len(nums) - 1
        ans = float('inf')
        index = -1
        while low <= high:
            mid = (low + high) // 2

            # Search space is already sorted
            # then nums[low] will always be
            # the minimum in that search space
            if nums[low] <= nums[high]:
                if nums[low] < ans:
                    index = low
                    ans = nums[low]
                break

            # If left part is sorted update the ans
            if nums[low] <= nums[mid]:
                if nums[low] < ans:
                    index = low
                    ans = nums[low]
                # Eliminate left half

            else:
                # update the ans if it
                # is less than nums[mid]                    ---- omkar
                if nums[mid] < ans:
                    index = mid
                    ans = nums[mid]
                # Eliminate right half
                high = mid - 1

        # Return the index as answer
        return index

# TC: O(log n).
# SC: O(1).


# --------------------------------------------------------------------

def findKRotation(self, nums):
        low, high = 0, len(nums) - 1

        while low < high:
            mid = (low + high) // 2

            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid

        return low


# same as finding mini bcz till mini the array elements gets rotated