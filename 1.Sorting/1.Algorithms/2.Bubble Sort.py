"""
Bubble Sort

Given an array of integers called nums, sort the array in non-decreasing order
using the bubble sort algorithm and return the sorted array.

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
    1. Pass 1: swap 4 and 1 -> [1, 4, 3, 2], then 4 and 3 -> [1, 3, 4, 2].
    2. Swap 4 and 2 -> [1, 3, 2, 4]. The largest value, 4, is in place.
    3. Pass 2: 1 and 3 stay put. Swap 3 and 2 -> [1, 2, 3, 4].
    4. Pass 3: 1 and 2 stay put. No swaps occurred, so the sort stops.

Source: https://takeuforward.org/practice/dsa/bubble-sort
"""

# =====================================================
# Solution:
# Approach: Adjacent swaps in nested loops with early exit.
# Pattern: A swap-free pass detects when a nearly sorted array is done.


class Solution:
    """
    Steps:
    - Compare adjacent elements and swap each out-of-order pair.
    - End each pass one position earlier once the largest value is in place.
    - Stop early if a pass makes no swaps.

    Related: Recursive Bubble Sort and Selection Sort.
    """

    # Bubble Sort Function
    def bubbleSort(self, nums):
        n = len(nums)
        # Traverse through the array
        for i in range(n - 1, -1, -1):
            # Track if swaps are made
            isSwapped = False
            for j in range(i):
                # Swap if next element is smaller
                if nums[j] > nums[j + 1]:
                    nums[j], nums[j + 1] = nums[j + 1], nums[j]
                    isSwapped = True
            ''' Break out of loop
             if no swaps done'''
            if not isSwapped:
                break
        return nums

# TC: O(n^2) average and worst case, O(n) best case.
# SC: O(1) auxiliary space.
