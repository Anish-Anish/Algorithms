"""
Quick Sorting

Given an array of integers called nums, sort the array in non-decreasing order
using the quick sort algorithm and return the sorted array.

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

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    nums[i] may contain duplicate values.

Worked example (start with [4, 1, 3, 2]):
    1. Suppose the random pivot is 3. Swap it to the front: [3, 1, 4, 2].
    2. The left scan stops at 4 and the right at 2. Swap them: [3, 1, 2, 4].
    3. The scans cross. Swap the pivot with 2: [2, 1, 3, 4].
    4. Recurse on [2, 1] and [4]. If the left pivot is 2, it swaps with 1.
    5. The single-element ranges need no work. Result: [1, 2, 3, 4].

Source: https://takeuforward.org/practice/dsa/quick-sorting
"""

import random

# =====================================================
# Solution:
# Approach: Random pivot + two-pointer partition + recursive calls.
# Pattern: A pivot in its final slot splits sorting into independent ranges.


class Solution:
    """
    Steps:
    - Choose a random pivot from the current range and move it to the front.
    - Scan inward from both sides and swap misplaced values.
    - When the scans cross, place the pivot at the right pointer.
    - Sort the ranges on either side of the pivot recursively.

    Related: Merge Sorting.
    """

    # Function to partition the array
    def partition(self, arr, low, high):
        # Choosing a random index between low and high
        randomIndex = low + random.randint(0, high - low)
        # Swap the random element with the first element
        arr[low], arr[randomIndex] = arr[randomIndex], arr[low]

        # Now choosing arr[low] as the pivot after the swap
        pivot = arr[low]
        # Starting index for left subarray
        i = low
        # Starting index for right subarray
        j = high

        while i < j:
            # Move i to the right until we find an element greater than the
            # pivot
            while arr[i] <= pivot and i <= high - 1:
                i += 1
            # Move j to the left until we find an element smaller than the pivot
            while arr[j] > pivot and j >= low + 1:
                j -= 1
            # Swap elements at i and j if i is still less than j
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]

        # Pivot placed in correct position
        arr[low], arr[j] = arr[j], arr[low]
        return j

    # Helper Function to perform the recursive quick sort
    def quickSortHelper(self, arr, low, high):
        # Base case: If the array has one or no elements, it's already sorted
        if low < high:
            # Get the partition index
            pIndex = self.partition(arr, low, high)
            # Sort the left subarray
            self.quickSortHelper(arr, low, pIndex - 1)
            # Sort the right subarray
            self.quickSortHelper(arr, pIndex + 1, high)

    # Function to perform quick sort on given array
    def quickSort(self, nums):
        # Get the size of array
        n = len(nums)

        # Perform quick sort
        self.quickSortHelper(nums, 0, n - 1)

        # Return sorted array
        return nums

# TC: O(n log n) best and average case, O(n^2) worst case.
# SC: O(n) recursion stack in the worst case.
