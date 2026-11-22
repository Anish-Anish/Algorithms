"""
Recursive Bubble Sort

Given an array of integers nums, sort the array in non-decreasing order using
the recursive Bubble Sort algorithm, and return the sorted array.

You must implement Bubble Sort using recursion only.
Do not use built-in sorting functions (sort, sorted, Arrays.sort, etc.).
A sorted array in non-decreasing order is an array where each element is greater
than or equal to the previous one.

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
    1 <= nums.length <= 1000
    -10^4 <= nums[i] <= 10^4
    nums[i] may contain duplicate values.

Worked example (start with [4, 1, 3, 2]):
    1. Size 4: swap 4 past 1, then 3, then 2.
    2. After these swaps: [1, 4, 3, 2] -> [1, 3, 4, 2] -> [1, 3, 2, 4].
    3. Size 3: 1 and 3 stay put. Swap 3 and 2 -> [1, 2, 3, 4].
    4. Size 2: 1 and 2 are already in order. No swap.
    5. Size 1: return from the base case and finish the recursion.

Source: https://takeuforward.org/practice/dsa/recursive-bubble-sort
"""

# =====================================================
# Solution:
# Approach: One adjacent-swap pass per recursive call.
# Pattern: Fixing the largest value leaves a prefix one item shorter.


class Solution:
    """
    Steps:
    - Return when the active prefix has one element.
    - Make one bubble pass to move the largest active value to the end.
    - Call the helper again with a prefix one element shorter.

    Related: Bubble Sort.
    """

    # Method to sort the array using recursive bubble sort
    def bubbleSort(self, nums):
        # Start the recursive sorting
        self.bubbleSortHelper(nums, len(nums))
        return nums

    # Helper function for recursive bubble sort
    def bubbleSortHelper(self, nums, n):
        # Base case: If the array size is 1 or less, it's already sorted
        if n == 1:
            return

        # Perform one pass of bubble sort
        for i in range(n - 1):
            if nums[i] > nums[i + 1]:
                # Swap if the current element is greater than the next
                nums[i], nums[i + 1] = nums[i + 1], nums[i]

        # Recursively call to sort the first n-1 elements
        self.bubbleSortHelper(nums, n - 1)

# TC: O(n^2).
# SC: O(n) recursion stack.
