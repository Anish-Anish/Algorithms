"""
Convert Min Heap to Max Heap

Given a min-heap in array representation named nums, convert it into a max-heap
and return the resulting array.

A min-heap is a complete binary tree where the key at the root is the minimum
among all keys present in a binary min-heap and the same property is recursively
true for all nodes in the Binary Tree.

A max-heap is a complete binary tree where the key at the root is the maximum
among all keys present in a binary max-heap and the same property is recursively
true for all nodes in the Binary Tree.

Since there can be multiple answers, the compiler will return true if it's
correct, else false.

Example 1:
    Input: nums = [10, 20, 30, 21, 23]
    Output: [30, 21, 23, 10, 20]
    Explanation:
        In the input min heap, 10 is the root (smallest).
        After conversion, 30 becomes the root (largest).
        Now every parent node is larger than its children:
        30 > 21, 30 > 23
        21 > 10, 23 > 20
        Hence it is a valid max heap.

Example 2:
    Input: nums = [-5, -4, -3, -2, -1]
    Output: [-1, -2, -3, -4, -5]
    Explanation:
        In the input min heap, -5 is the root (smallest among negatives).
        After conversion, -1 becomes the root (largest among negatives).
        Now every parent node is larger than its children:
        -1 > -2, -1 > -3
        -2 > -4, -3 > -5
        Hence it is a valid max heap.

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    nums represents a min-heap

Worked example:
    1. In min-heap [1, 2, 3], choose the greater child 3.
    2. Swap it to the root to obtain max-heap [3, 2, 1].

Source:
https://takeuforward.org/practice/dsa/convert-min-heap-to-max-heap
"""

# =====================================================
# Solution:
# Approach: Build a max-heap by sifting each internal node down.
# Pattern: The same array layout supports either heap ordering.


class Solution:
    """
    Steps:
    - Treat the array nums as a complete binary tree.
    - Left child of index i → 2*i + 1.
    - Right child of index i → 2*i + 2.

    Related: Check if an array represents a min heap.
    """

    # Function to recursively heapify the array downwards
    def heapifyDown(self, arr, ind):
        n = len(arr)  # Size of the array

        # To store the index of largest element
        largestInd = ind

        # Indices of the left and right children
        leftChildInd = 2*ind + 1
        rightChildInd = 2*ind + 2

        # If the left child holds larger value, update the largest index
        if leftChildInd < n and arr[leftChildInd] > arr[largestInd]:
            largestInd = leftChildInd

        # If the right child holds larger value, update the largest index
        if rightChildInd < n and arr[rightChildInd] > arr[largestInd]:
            largestInd = rightChildInd

        # If the largest element index is updated
        if largestInd != ind:
            # Swap the largest element with the current index
            arr[largestInd], arr[ind] = arr[ind], arr[largestInd]

            # Recursively heapify the lower subtree
            self.heapifyDown(arr, largestInd)
        return

    def minToMaxHeap(self, nums):
        n = len(nums)

        # Iterate backwards on the non-leaf nodes
        for i in range(n//2 - 1, -1, -1):
            # Heapify each node downwards
            self.heapifyDown(nums, i)

        return nums

# TC: O(N).
# SC: O(log N).
