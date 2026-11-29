"""
K-th Largest element in an array

Given an array nums, return the k^th largest element in the array.

Example 1:
    Input: nums = [1, 2, 3, 4, 5], k = 2
    Output: 4

Example 2:
    Input: nums = [-5, 4, 1, 2, -3], k = 5
    Output: -5

Constraints:
    1 <= nums.length <= 10^5
    -1000 <= nums[i] <= 1000
    1 <= k <= nums.length

Worked example:
    1. In [4, 1, 7, 5], the two greatest values are 7 and 5.
    2. For k = 2 return 5.

Source:
https://takeuforward.org/practice/dsa/k-th-largest-element-in-an-array
"""

import random

# =====================================================
# Brute + Better:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteBetter:
    """
    Steps:
    - Scan candidates directly.
    - A direct scan is practical when the candidate set is small.

    Related: Heap Sort.
    """

    # Function to get the Kth largest element
    def kthLargestElement(self, nums, k):

        # Min-heap data structure
        import heapq
        pq = []

        # Add the first K elements in the Min-heap
        for i in range(k):
            heapq.heappush(pq, nums[i])

        # Process the rest of the elements
        for i in range(k, len(nums)):
            # Check if a new larger element is found
            if nums[i] > pq[0]:
                heapq.heappop(pq)  # remove the smallest from the min-heap

                # Add the current element to the min-heap
                heapq.heappush(pq, nums[i])

        return pq[0]  # Return the kth largest element

# TC: O(N*logK).
# SC: O(K).

# =====================================================
# Optimal Approach:
# Approach: Maintain the greatest k values or select by sorted rank.
# Pattern: The smallest of the greatest k values is the kth largest overall.


class Solution:
    """
    Steps:
    - A random index within the current search range is chosen as the pivot to
      reduce the risk of worst-case time complexity.
    - The pivot element is swapped with the leftmost element to simplify the
      partitioning process.
    - Elements greater than the pivot are moved to the left portion of the
      array.

    Related: Heap Sort.
    """

    # Function to get the Kth largest element
    def kthLargestElement(self, nums, k):
        # Return -1, if the Kth largest element does not exist
        if k > len(nums):
            return -1

        # Pointers to mark the part of working array
        left, right = 0, len(nums) - 1

        # Until the Kth largest element is found
        while True:
            # Get the pivot index
            pivotIndex = self.randomIndex(left, right)

            # Update the pivotIndex
            pivotIndex = (
                self.partitionAndReturnIndex(nums, pivotIndex, left, right)
            )

            # If Kth largest element is found, return
            if pivotIndex == k - 1:
                return nums[pivotIndex]

            # Else adjust the end pointers in array
            elif pivotIndex > k - 1:
                right = pivotIndex - 1
            else:
                left = pivotIndex + 1

    # Function to get a random index
    def randomIndex(self, left, right):
        # Length of the array
        length = right - left + 1

        # Return a random index from the array
        return random.randint(left, right)

    # Function to perform the partition and return the updated index of pivot
    def partitionAndReturnIndex(self, nums, pivotIndex, left, right):
        pivot = nums[pivotIndex]  # Get the pivot element

        # Swap the pivot with the left element
        nums[left], nums[pivotIndex] = nums[pivotIndex], nums[left]

        ind = left + 1  # Index to mark the start of right portion

        # Traverse on the array
        for i in range(left + 1, right + 1):
            # If the current element is greater than the pivot
            if nums[i] > pivot:
                # Place the current element in the left portion
                nums[ind], nums[i] = nums[i], nums[ind]

                # Move the right portion index
                ind += 1

        # Place the pivot at the correct index
        nums[left], nums[ind - 1] = nums[ind - 1], nums[left]

        return ind - 1  # Return the index of pivot now

# TC: O(N).
# SC: O(1).
