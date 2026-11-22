"""
Recursive Insertion Sort

Given an array of integers nums, sort the array in non-decreasing order using
the recursive Insertion Sort algorithm, and return the sorted array.

You must implement Insertion Sort using recursion only.
Do not use loops (like for or while) or built-in sorting functions (sort,
Arrays.sort, etc.).
A sorted array in non-decreasing order is an array where each element is greater
than or equal to all elements that come before it.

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
    1. Recurse on prefixes of sizes 4, 3, 2, and 1. The prefix [4] is sorted.
    2. Return to size 2. Shift 4 right and insert 1: [1, 4, 3, 2].
    3. Return to size 3. Shift 4 right and insert 3: [1, 3, 4, 2].
    4. Return to size 4. Shift 4 and 3 right and insert 2: [1, 2, 3, 4].

Source note: TUF shows the same Python code on both tabs, including a shift
loop.

Source: https://takeuforward.org/practice/dsa/recursive-insertion-sort
"""

# =====================================================
# Brute:
# Approach: Recurse on the prefix, then insert the last value with shifts.
# Pattern: If the prefix is sorted, only the final value needs placement.


class SolutionBrute:
    """
    Steps:
    - Return when the active prefix has at most one element.
    - Recursively sort the prefix that excludes its last element.
    - Shift values larger than the last element one place to the right.
    - Place the last element in the gap.

    Related: Insertion Sorting.
    """

    # Method to sort the array using recursive insertion sort
    def insertionSort(self, nums):
        # Start the recursive sorting
        self.insertionSortHelper(nums, len(nums))
        return nums

    # Helper function for recursive insertion sort
    def insertionSortHelper(self, nums, n):
        # Base case: If the size is 1, it's already sorted
        if n <= 1:
            return

        # Recursively sort the first n-1 elements
        self.insertionSortHelper(nums, n - 1)

        # Insert the nth element into its correct position in the sorted part
        last = nums[n - 1]
        j = n - 2

        # Step 1: Shift elements to the right to make room for the last element
        while j >= 0 and nums[j] > last:
            nums[j + 1] = nums[j]
            j -= 1

        # Step 2: Place the last element at its correct position
        nums[j + 1] = last

# TC: O(n^2) worst case.
# SC: O(n) recursion stack.

# =====================================================
# Optimal:
# Approach: Recurse on the prefix, then insert the last value with shifts.
# Pattern: If the prefix is sorted, only the final value needs placement.


class Solution:
    """
    Steps:
    - Return when the active prefix has at most one element.
    - Recursively sort the prefix that excludes its last element.
    - Shift values larger than the last element one place to the right.
    - Place the last element in the gap.

    Related: Insertion Sorting.
    """

    # Method to sort the array using recursive insertion sort
    def insertionSort(self, nums):
        # Start the recursive sorting
        self.insertionSortHelper(nums, len(nums))
        return nums

    # Helper function for recursive insertion sort
    def insertionSortHelper(self, nums, n):
        # Base case: If the size is 1, it's already sorted
        if n <= 1:
            return

        # Recursively sort the first n-1 elements
        self.insertionSortHelper(nums, n - 1)

        # Insert the nth element into its correct position in the sorted part
        last = nums[n - 1]
        j = n - 2

        # Step 1: Shift elements to the right to make room for the last element
        while j >= 0 and nums[j] > last:
            nums[j + 1] = nums[j]
            j -= 1

        # Step 2: Place the last element at its correct position
        nums[j + 1] = last

# TC: O(n^2) worst case.
# SC: O(n) recursion stack.
