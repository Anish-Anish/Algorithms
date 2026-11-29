"""
Check if an array represents a min heap

Given an array of integers nums. Check whether the array represents a binary
min-heap or not. Return true if it does, otherwise return false.

A binary min-heap is a complete binary tree where the key at the root is the
minimum among all keys present in a binary min-heap and the same property is
recursively true for all nodes in a Binary Tree.

Example 1:
    Input: nums = [10, 20, 30, 21, 23]
    Output: true
    Explanation: Each node has a lower or equal value than its children.

Example 2:
    Input: nums = [10, 20, 30, 25, 15]
    Output: false
    Explanation: The node with value 20 has a child with value 15, thus it is
        not a min-heap.

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    The array represents a complete binary tree.

Worked example:
    1. In [1, 4, 2], check that 1 is at most 4 and 2.
    2. Both comparisons pass, so it is a min-heap.

Source:
https://takeuforward.org/practice/dsa/check-if-an-array-represents-a-min-heap-
"""

# =====================================================
# Solution:
# Approach: Check the parent-child ordering for each heap index.
# Pattern: Local heap comparisons imply the minimum lies above all descendants.


class Solution:
    """
    Steps:
    - Iterate over the non-leaf nodes as the leaf-nodes follow the min-heap
      property by-default.
    - For each non-leaf node, check if its left child or the right child (if
      they exist) has a smaller value than the parent node.
    - If a child node is found having smaller value than the parent, then the
      parent node violates the min-heap property and the function can return the
      false.

    Related: Implement Max Heap.
    """

    # Function to check if the given array is a min-heap
    def isHeap(self, nums):
        n = len(nums)  # Size of the array

        # Iterate on the non-leaf nodes from the back
        for i in range(n//2 - 1, -1, -1):
            leftChildInd = 2*i + 1
            rightChildInd = 2*i + 2

            # If left child has a smaller value than the parent
            if leftChildInd < n and nums[leftChildInd] < nums[i]:
                return False

            # If right child has a smaller value than parent
            if rightChildInd < n and nums[rightChildInd] < nums[i]:
                return False

        return True

# TC: O(N).
# SC: O(1).
