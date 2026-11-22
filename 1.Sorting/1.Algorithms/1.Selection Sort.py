"""
Selection Sort

Given an array of integers nums, sort the array in non-decreasing order using
the selection sort algorithm and return the sorted array.

A sorted array in non-decreasing order is an array where each element is greater
than or equal to all previous elements in the array.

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
    1. Pick the smallest value, 1, and swap it with 4: [1, 4, 3, 2].
    2. In the unsorted suffix [4, 3, 2], pick 2 and swap it with 4: [1, 2, 3,
       4].
    3. In the suffix [3, 4], 3 is already first, so no swap is needed.
    4. Only 4 remains. The array is sorted.

Source: https://takeuforward.org/practice/dsa/selection-sort
"""

# =====================================================
# Solution:
# Approach: Two nested loops: find the minimum and swap once per pass.
# Pattern: Choose selection sort for small inputs when writes are costly.


class Solution:
    """
    Steps:
    - Advance the start of the unsorted suffix one position at a time.
    - Scan the suffix for its smallest element.
    - Swap it into the first position of the suffix if needed.

    Related: Insertion Sorting and Bubble Sort.
    """

    def selectionSort(self, nums):
        # Loop through unsorted part
        # of the array (0 to n-2)
        for i in range(len(nums) - 1):
            ''' Assume current
            element is minimum '''
            min_index = i

            '''Find actual minimum in
            unsorted part (i+1 to n-1) '''
            for j in range(i + 1, len(nums)):
                if nums[j] < nums[min_index]:
                    min_index = j

            ''' Swap only if minIndex
            changed (optimization) '''
            if min_index != i:
                nums[i], nums[min_index] = nums[min_index], nums[i]

        return nums

# TC: O(n^2).
# SC: O(1) auxiliary space.
