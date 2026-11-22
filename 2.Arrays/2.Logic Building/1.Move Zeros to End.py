"""
Move Zeros to End

Given an integer array nums, move all the 0's to the end of the array. The
relative order of the other elements must remain the same.

This must be done in place, without making a copy of the array.

Example 1:
    Input: nums = [0, 1, 4, 0, 5, 2]
    Output: [1, 4, 5, 2, 0, 0]
    Explanation:
        Both the zeroes are moved to the end and the order of the other elements
        stay the same

Example 2:
    Input: nums = [0, 0, 0, 1, 3, -2]
    Output: [1, 3, -2, 0, 0, 0]
    Explanation:
        All 3 zeroes are moved to the end and the order of the other elements
        stay the same

Example 3:
    Input: nums = [0, 20, 0, -20, 0, 20]
    Output: [20, -20, 20, 0, 0, 0]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
"""

from typing import List

# =====================================================
# Brute:
# Approach: Buffer nonzeros, copy them back, then fill with zeros.
# Pattern: A buffer makes it easy to keep the original nonzero order.


class SolutionBrute:
    """
    Steps:
    - Declare a temporary array to store all the non-zero elements. Traverse the
      original array and copy all non-zero elements to the temporary array.
    - Overwrite the original array's starting positions with the elements from
      the temporary array.
    - Fill the remaining positions in the original array with zeros.

    Related: Remove duplicates from sorted array.
    """

    # Function to move zeroes to the end
    def moveZeroes(self, nums: List[int]) -> None:
        n = len(nums)

        # Create a temporary array
        # to store non-zero elements
        temp = [0] * n
        count = 0

        # Copy non-zero elements to temp
        for i in range(n):
            if nums[i] != 0:
                temp[count] = nums[i]
                count += 1

        # Copy non-zero elements back to nums
        for i in range(count):
            nums[i] = temp[i]

        # Fill the rest with zeroes
        for i in range(count, n):
            nums[i] = 0

# TC: O(2*N), O(N) for copying non-zero elements from the original to the
#     temporary array. O(X) for again copying it back from the temporary to the
#     original array. O(N-X) for filling zeros in the original array. Here N is
#     the size of the array and X is the number of non-zero elements.
# SC: O(N), for using a temporary array to solve this problem and the maximum
#     size of the array can be N in the worst case.

# =====================================================
# Optimal:
# Approach: Read and write pointers with in-place swaps.
# Pattern: Pack kept values into the next free slot as you scan.


class Solution:
    """
    Steps:
    - Start by taking two pointers, i and j. Initialize j = 0. The pointer j
      will track the position where the next non-zero element should be placed.
    - Traverse the array using pointer i from index 0 to n − 1.
    - Whenever i encounters a non-zero element, swap the elements at positions i
      and j. This moves the non-zero element toward the front of the array.
    - After performing the swap, increment j by 1. This updates j to the next
      position where the following non-zero element should be placed.
    - If the current element at i is zero, simply move i forward without making
      any changes.
    - Repeat the process until i reaches the end of the array. By the end of the
      traversal, all non-zero elements will be shifted to the front of the array
      in their original order, and all zeros will automatically move to the end.

    Related: Remove duplicates from sorted array.
    """

    def moveZeroes(self, nums):
        # j points to the position where next non-zero should go
        j = 0

        # Loop through each element in the array
        for i in range(len(nums)):
            # If current element is non-zero
            if nums[i] != 0:
                # Swap with the element at index j
                nums[i], nums[j] = nums[j], nums[i]

                # Move j forward
                j += 1

# TC: O(N), where N is size of the array, as we are traversing the array once.
# SC: O(1) , as no use of any extra space is done to solve this problem.
