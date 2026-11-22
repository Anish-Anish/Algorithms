"""
Merge Sorting

Given an array of integers, nums, sort the array in non-decreasing order using
the merge sort algorithm. Return the sorted array.

A sorted array in non-decreasing order is one in which each element is either
greater than or equal to all the elements to its left in the array.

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
    1 <= nums.length <= 10^6
    -10^4 <= nums[i] <= 10^4
    nums[i] may contain duplicate values.

Worked example (start with [4, 1, 3, 2]):
    1. Split into [4, 1] and [3, 2]. Split both halves into single values.
    2. Merge [4] with [1] to get [1, 4]. Merge [3] with [2] to get [2, 3].
    3. Compare 1 with 2 and take 1. Compare 4 with 2 and take 2.
    4. Compare 4 with 3 and take 3. Append the remaining 4.
    5. The final merge gives [1, 2, 3, 4].

Source: https://takeuforward.org/practice/dsa/merge-sorting
"""

# =====================================================
# Solution:
# Approach: Divide and conquer + two-pointer merge with a buffer.
# Pattern: Two sorted halves can be combined in one linear pass.


class Solution:
    """
    Steps:
    - Split the current range at its midpoint until ranges have one value.
    - Recursively sort the left and right halves.
    - Merge by taking the smaller front value from either half.
    - Append any remaining values and copy the merged range back.

    Related: Quick Sorting and Count Inversions.
    """

    # Function to merge two sorted halves of the array
    def merge(self, arr, low, mid, high):
        # Temporary array to store merged elements
        temp = []
        left = low
        right = mid + 1

        # Loop until subarrays are exhausted
        while left <= mid and right <= high:
            # Compare left and right elements
            if arr[left] <= arr[right]:
                # Add left element to temp
                temp.append(arr[left])
                # Move left pointer
                left += 1
            else:
                # Add right element to temp
                temp.append(arr[right])
                # Move right pointer
                right += 1

        # Adding the remaining elements of left half
        while left <= mid:
            temp.append(arr[left])
            left += 1

        # Adding the remaining elements of right half
        while right <= high:
            temp.append(arr[right])
            right += 1

        # Transferring the sorted elements to arr
        for i in range(low, high + 1):
            arr[i] = temp[i - low]

    # Helper function to perform merge sort from low to high
    def mergeSortHelper(self, arr, low, high):
        # Base case: if the array has only one element
        if low >= high:
            return

        # Find the middle index
        mid = (low + high) // 2
        # Recursively sort the left half
        self.mergeSortHelper(arr, low, mid)
        # Recursively sort the right half
        self.mergeSortHelper(arr, mid + 1, high)
        # Merge the sorted halves
        self.merge(arr, low, mid, high)

    # Function to perform merge sort on the given array
    def mergeSort(self, nums):
        n = len(nums) # Size of array

        # Perform Merge sort on the whole array
        self.mergeSortHelper(nums, 0, n - 1)

        # Return the sorted array
        return nums

# TC: O(n log n).
# SC: O(n) auxiliary space.
