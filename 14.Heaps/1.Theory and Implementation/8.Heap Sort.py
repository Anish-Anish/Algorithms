"""
Heap Sort

Given an array of integers nums, sort the array in non-decreasing order using
the heap sort algorithm. Sort the given array itself, there is no need to return
anything.

A sorted array in non-decreasing order is one in which each element is either
greater than or equal to all the elements to its left in the array.

Example 1:
    Input: nums = [7, 4, 1, 5, 3]
    Output: [1, 3, 4, 5, 7]
    Explanation: 1 <= 3 <= 4 <= 5 <= 7.
        One possible way to get the sorted array using heapSort :
        [7, 4, 1, 5, 3] -> [3, 4, 1, 5, 7]
        -> [5, 4, 1, 3, 7] -> [3, 4, 1, 5, 7]
        -> [4, 3, 1, 5, 7] -> [1, 3, 4, 5, 7]
        -> [3, 1, 4, 5, 7] -> [1, 3, 4, 5, 7]
        -> [1, 3, 4, 5, 7] -> [1, 3, 4, 5, 7]

Example 2:
    Input: nums = [5, 4, 4, 1, 1]
    Output: [1, 1, 4, 4, 5]
    Explanation: 1 <= 1 <= 4 <= 4 <= 5.
        Thus the array is sorted in non-decreasing order.

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    nums[i] may contain duplicate values.

Worked example:
    1. Build a max-heap from [3, 1, 2].
    2. Move 3 to the final position and restore the shorter heap. Then move 2 to
       get [1, 2, 3].

Source:
https://takeuforward.org/practice/dsa/heap-sort
"""

# =====================================================
# Solution:
# Approach: Build a max-heap and move its maximum to the sorted suffix.
# Pattern: Each extraction fixes the next largest element at the right end.


class Solution:
    """
    Steps:
    - Rearrange the elements of the array and build a max-heap.
    - Start iterating with the whole array being unsorted initially.
    - Swap the element at index 0 (the largest) with the element at the last
      position in the unsorted portion of the array. The largest element is now
      at the end, in its correct sorted position.

    Related: Convert Min Heap to Max Heap.
    """

    def heapifyDown(self, arr, last, ind):
        # Index of largest element
        largestInd = ind

        # Indices of the left and right children
        leftChildInd = 2 * ind + 1
        rightChildInd = 2 * ind + 2

        # If the left child holds larger value, update the largest index
        if leftChildInd <= last and arr[leftChildInd] > arr[largestInd]:
            largestInd = leftChildInd

        # If the right child holds larger value, update the largest index
        if rightChildInd <= last and arr[rightChildInd] > arr[largestInd]:
            largestInd = rightChildInd

        # If the largest element index is updated
        if largestInd != ind:
            # Swap the largest element with the current index
            arr[largestInd], arr[ind] = arr[ind], arr[largestInd]

            # Recursively heapify the lower subtree
            self.heapifyDown(arr, last, largestInd)
        return

    # Function to build Max-heap from the given array
    def buildMaxHeap(self, nums):
        n = len(nums)

        # Iterate backwards on the non-leaf nodes
        for i in range(n // 2 - 1, -1, -1):
            # Heapify each node downwards
            self.heapifyDown(nums, n - 1, i)
        return

    # Function to sort the array using heap-sort
    def heapSort(self, nums):
        # Function call to build a max-heap from the given array
        self.buildMaxHeap(nums)

        # To store the last Index
        last = len(nums) - 1

        # Until there are elements left to sort in the array
        while last > 0:
            # Swap the greatest element to the current last index
            nums[0], nums[last] = nums[last], nums[0]
            last -= 1  # Decrement the last index

            if last > 0:
                # Heapify down the root
                self.heapifyDown(nums, last, 0)

        return

# TC: O(N*logN).
# SC: O(logN).
