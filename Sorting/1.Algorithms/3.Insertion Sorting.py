"""
Insertion Sorting

Given an array of integers called nums, sort the array in non-decreasing order
using the insertion sort algorithm and return the sorted array.

A sorted array in non-decreasing order is an array where each element is greater
than or equal to all preceding elements in the array.

Example 1:
    Input: nums = [7, 4, 1, 5, 3]
    Output: [1, 3, 4, 5, 7]
    Explanation: 1 <= 3 <= 4 <= 5 <= 7.
        Thus the array is sorted in non-decreasing order.

Example 2:
    Input: nums = [5, 4, 4, 1, 1]
    Output: [1, 1, 4, 4, 5]
    Explanation: 1 <= 1 <= 4 <= 4 <= 5.
        Thus the array is sorted in non-decreasing order.

Example 3:
    Input: nums = [3, 2, 3, 4, 5]
    Output: [2, 3, 3, 4, 5]

Constraints:
    1 <= nums.length <= 1000
    -10^4 <= nums[i] <= 10^4
    nums[i] may contain duplicate values.

Worked example (start with [4, 1, 3, 2]):
    1. Treat [4] as the initial sorted prefix.
    2. Take 1. Shift 4 right and insert 1: [1, 4, 3, 2].
    3. Take 3. Shift 4 right and insert 3 after 1: [1, 3, 4, 2].
    4. Take 2. Shift 4 and 3 right, then insert 2 after 1: [1, 2, 3, 4].

Source: https://takeuforward.org/practice/dsa/insertion-sorting
"""

# =====================================================
# Solution:
# Approach: Grow a sorted prefix by shifting larger values right.
# Pattern: Insertion works well when new values only need a short shift.


class Solution:
    """
    Steps:
    - Treat the first element as a sorted prefix.
    - Take the next element as the key and shift larger values right.
    - Insert the key in the gap and repeat for the remaining elements.

    Related: Recursive Insertion Sort and Selection Sort.
    """

    # Function to sort the array using insertion sort
    def insertionSort(self, nums):
        n = len(nums) # Size of the array

        # For every element in the array
        for i in range(1, n):
            key = nums[i] # Current element as key
            j = i - 1

            # Shift elements that are greater than key by one position
            while j >= 0 and nums[j] > key:
                nums[j + 1] = nums[j]
                j -= 1

            nums[j + 1] = key # Insert key at correct position

        return nums

# TC: O(n^2) average and worst case, O(n) best case.
# SC: O(1) auxiliary space.
