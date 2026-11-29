"""
Build heap from a given Array

Given an array of integers nums, convert it in-place into a min-heap.

A binary min-heap is a complete binary tree where the key at the root is the
minimum among all keys present in a binary min-heap and the same property is
recursively true for all nodes in a Binary Tree.

Note

Since multiple valid min-heaps can be formed from the same input array, the
output may not be unique.

Therefore, the platform will validate the returned array and print:

True if the returned array is a valid min-heap.

False if the returned array is not a valid min-heap.

Example 1:
    Input: nums = [6, 5, 2, 7, 1, 7]
    Output: [1, 5, 2, 7, 6, 7]
    Explanation: nums[0] <= nums[1], nums[2]
        nums[1] <= nums[3], nums[4]
        nums[2] <= nums[5]

Example 2:
    Input: nums = [2, 3, 4, 1, 7, 3, 9, 4, 6]
    Output: [1, 2, 3, 3, 7, 4, 9, 4, 6]
    Explanation: nums[0] <= nums[1], nums[2]
        nums[1] <= nums[3], nums[4]
        nums[2] <= nums[5], nums[6]
        nums[3] <= nums[7], nums[8]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4

Worked example:
    1. In [3, 1, 2], compare root 3 with its smaller child 1.
    2. Swap them to form min-heap [1, 3, 2].

Source:
https://takeuforward.org/practice/dsa/build-heap-from-a-given-array
"""

# =====================================================
# Solution:
# Approach: Sift down internal nodes from the bottom up.
# Pattern: Once both children are heaps, sifting the parent completes its.


class Solution:
    """
    Steps:
    - Start from the last non-leaf node in the array, as leaf nodes are already
      min-heaps.
    - Perform a downward heapify operation on each node, ensuring the heap
      property (the parent is smaller than its children) is maintained.
    - The heapify operation compares the current node with its children, swaps
      it with the smallest child if necessary, and recursively heapifies the
      affected subtree.

    Related: Heapify Algorithm.
    """

    # Function to recursively heapify the array downwards
    def heapifyDown(self, arr, ind):
        n = len(arr) # Size of the array

        # Index of smallest element
        smallest_Ind = ind

        # Indices of the left and right children
        leftChild_Ind = 2*ind + 1
        rightChild_Ind = 2*ind + 2

        # If the left child holds smaller value, update the smallest index
        if leftChild_Ind < n and arr[leftChild_Ind] < arr[smallest_Ind]:
            smallest_Ind = leftChild_Ind

        # If the right child holds smaller value, update the smallest index
        if rightChild_Ind < n and arr[rightChild_Ind] < arr[smallest_Ind]:
            smallest_Ind = rightChild_Ind

        # If the smallest element index is updated
        if smallest_Ind != ind:
            # Swap the smallest element with the current index
            arr[smallest_Ind], arr[ind] = arr[ind], arr[smallest_Ind]

            # Recursively heapify the lower subtree
            self.heapifyDown(arr, smallest_Ind)

        return

    # Function to convert given array into a min-heap
    def buildMinHeap(self, nums):
        n = len(nums)

        # Iterate backwards on the non-leaf nodes
        for i in range(n // 2 - 1, -1, -1):
            # Heapify each node downwards
            self.heapifyDown(nums, i)

# TC: O(N).
# SC: O(log2N).
