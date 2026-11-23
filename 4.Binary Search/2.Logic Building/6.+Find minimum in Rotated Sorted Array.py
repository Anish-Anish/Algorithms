"""
Find minimum in Rotated Sorted Array

Given an integer array nums of size N, sorted in ascending order with distinct
values, and then rotated an unknown number of times (between 1 and N), find the
minimum element in the array.

Example 1:
    Input: nums = [4, 5, 6, 7, 0, 1, 2, 3]
    Output: 0
    Explanation:
        Here, the element 0 is the minimum element in the array.

Example 2:
    Input: nums = [3, 4, 5, 1, 2]
    Output: 1
    Explanation:
        Here, the element 1 is the minimum element in the array.

Constraints:
    n == nums.length
    1 <= n <= 10^4
    -10^4 <= nums[i] <= 10^4
    All the integers of nums are unique.
    nums is sorted and rotated between 1 and n times.

Worked example:
    1. In [4, 5, 1, 2, 3], the midpoint begins the sorted right half [1, 2, 3].
    2. Its minimum is 1. The other half contains 4 and 5, so 1 stays the answer.

Source:
https://takeuforward.org/practice/dsa/find-minimum-in-rotated-sorted-array
"""

# =====================================================
# Linear Search:
# Approach: One scan tracking the minimum.
# Pattern: A running minimum works even when the rotation is unknown.


class SolutionLinearSearch:
    """
    Steps:
    - Compare each element with the current smallest value.
    - Return the smallest value seen.

    Related: Find out how many times the array is rotated.
    """

    # Function to find minimum element in a list
    def findMin(self, arr):

        # Initialize mini to maximum float value
        mini = float('inf')
        for num in arr:

            # Update mini with the
            # smaller of mini and num
            mini = min(mini, num)
        # Return the minimum element found
        return mini

# TC: O(n).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Use the first value of each sorted half as a candidate.
# Pattern: In a sorted segment, its minimum is already at the left edge.


class Solution:
    """
    Steps:
    - Identify which half is sorted and record its first value.
    - Discard that half and look for a smaller candidate in the other half.

    Related: Find out how many times the array is rotated.
    """

    # Function to find minimum element
    # in a rotated sorted array
    def findMin(self, arr):
        # Initialize low and high indices
        low, high = 0, len(arr) - 1

        # Initialize ans to maximum integer value
        ans = float('inf')
        while low <= high:
            mid = (low + high) // 2

            # Check if left part is sorted
            if arr[low] <= arr[mid]:
                # Update ans with minimum
                # of ans and arr[low]
                ans = min(ans, arr[low])

                # Move to the right part
                low = mid + 1
            else:
                # Update ans with minimum
                # of ans and arr[mid]

                #  [ 7,8,1,2,3,4,5,6]
                #    l     m       h     -> in this case the if low <= mid will fail
                ans = min(ans, arr[mid])

                # Move to the left part
                high = mid - 1

        # Return the minimum element found
        return ans

# TC: O(log n).
# SC: O(1).




# --------------------------------------------------------------------

def findMin(self, nums):
        low, high = 0, len(nums) - 1

        while low < high:
            mid = (low + high) // 2

            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid

        return nums[low]

