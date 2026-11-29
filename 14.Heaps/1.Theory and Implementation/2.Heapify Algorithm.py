"""
Heapify Algorithm

Given an array nums representing a min-heap and two integers ind and val, set
the value at index ind (0-based) to val and perform the heapify algorithm such
that the resulting array follows the min-heap property.

Modify the original array in-place, no need to return anything.

Example 1:
    Input: nums = [1, 4, 5, 5, 7, 6], ind = 5, val = 2
    Output: [1, 4, 2, 5, 7, 5]
    Explanation: After setting index 5 to 2, the resulting heap in array form =
        [1, 4, 5, 5, 7, 2]
        Parent of nums[5] = nums[2] = 5 > nums[5] = 2, so they are swapped.
        Final array = [1, 4, 2, 5, 7, 5]

Example 2:
    Input: nums = [2, 4, 3, 6, 5, 7, 8, 7], ind = 0, val = 7
    Output: [3, 4, 7, 6, 5, 7, 8, 7]
    Explanation: After setting index 0 to 7, the resulting heap in array form
        =[7, 4, 3, 6, 5, 7, 8, 7]
        The parent of nums[2] = nums[0] = 7 > nums[2] = 3, so they are swapped.
        No further swaps are needed.
        Final array = [3, 4, 7, 6, 5, 7, 8, 7]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    0 <= ind < nums.length
    -10^4 <= val <= 10^4
    nums represents a min-heap

Worked example:
    1. In min-heap [1, 3, 5], replace index 2 with 0.
    2. Compare with parent 1 and swap to obtain [0, 3, 1].

Source:
https://takeuforward.org/practice/dsa/heapify-algorithm
"""

# =====================================================
# Solution:
# Approach: Replace the key and sift in the required direction.
# Pattern: A single key change can only violate the heap along its ancestor or.


class Solution:
    """
    Steps:
    - The value at the specified index is updated to the given value.
    - If the new value is smaller than the original, the array is heapfied
      upwards, otherwise the array is heapified downwards.
    - Starting from the updated index, the value is compared with its parent.

    Related: Build heap from a given Array.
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

    # Function to recursively heapify the array upwards
    def heapifyUp(self, arr, ind):
        parent_Ind = (ind - 1)//2

        # If current index holds smaller value than the parent
        if ind > 0 and arr[ind] < arr[parent_Ind]:
            # Swap the values at the two indices
            arr[ind], arr[parent_Ind] = arr[parent_Ind], arr[ind]

            # Recursively heapify the upper nodes
            self.heapifyUp(arr, parent_Ind)

        return

    # Function to implement the heapify algorithm for a min-heap
    def heapify(self, nums, ind, val):
        # If the current value is replaced with a smaller value
        if nums[ind] > val:
            nums[ind] = val
            self.heapifyUp(nums, ind)
        # Else if the current value is replaced with a larger value
        else:
            nums[ind] = val
            self.heapifyDown(nums, ind)

        return

# TC: O(log2N).
# SC: O(log2N).
