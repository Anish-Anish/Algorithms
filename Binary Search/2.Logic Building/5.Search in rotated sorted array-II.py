"""
Search in rotated sorted array-II

Given an integer array nums, sorted in ascending order (may contain duplicate
values) and a target value k. Now the array is rotated at some pivot point
unknown to you. Return True if k is present and otherwise, return False.

Example 1:
    Input: nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6], k = 3
    Output: True
    Explanation:
        The element 3 is present in the array. So, the answer is True.

Example 2:
    Input: nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6], k = 10
    Output: False
    Explanation:
        The element 10 is not present in the array. So, the answer is False.

Constraints:
    1 <= nums.length <= 10^4
    -10^4 <= nums[i] <= 10^4
    nums is guaranteed to be rotated at some pivot.
    -10^4 <= k <= 10^4

Worked example:
    1. Search [2, 2, 2, 3, 1, 2] for 3. Both endpoints and the first midpoint
       are 2.
    2. Trim the endpoints. The sorted left half then excludes 3, so go right and
       find it.

Source: https://takeuforward.org/practice/dsa/search-in-rotated-sorted-array-2
"""

# =====================================================
# Brute:
# Approach: Linear membership scan.
# Pattern: A direct scan handles duplicate values without extra cases.


class SolutionBrute:
    """
    Steps:
    - Visit each element and return true on a match.
    - Return false if the target never appears.

    Related: Search in rotated sorted array-I.
    """

    # Function to search for the target element in a rotated sorted array
    def searchInARotatedSortedArrayII(self, nums, k):
        n = len(nums)

        # Traverse the array to find the target element
        for i in range(n):
            # If the current element matches the target, return true
            if nums[i] == k:
                return True
        # If the target is not found, return false
        return False

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Rotated binary search that trims ambiguous equal endpoints.
# Pattern: Equal endpoints can hide which half is sorted, so shrink first.


class Solution:
    """
    Steps:
    - Check the midpoint. If left, midpoint, and right are equal, trim both
      ends.
    - Otherwise identify the sorted half and use its range to decide where to
      go.

    Related: Search in rotated sorted array-I.
    """

    # Function to search for the k element
    # in a rotated sorted array with duplicates
    def searchInARotatedSortedArrayII(self, nums, k):
        n = len(nums)
        low, high = 0, n - 1

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # Check if mid points to k
            if nums[mid] == k:
                return True

            # Handle duplicates: if nums[low], nums[mid], and nums[high] are
            # equal
            if nums[low] == nums[mid] == nums[high]:
                low += 1
                high -= 1
                continue

            # Check if the left part is sorted
            if nums[low] <= nums[mid]:
                # Eliminate the right part if k exists in the left sorted part
                if nums[low] <= k <= nums[mid]:
                    high = mid - 1
                # Otherwise eliminate the left part
                else:
                    low = mid + 1
            else:
                # If the right part is sorted and k exists in the right sorted
                # part, eliminate the left part
                if nums[mid] <= k <= nums[high]:
                    low = mid + 1
                # Otherwise eliminate the right part
                else:
                    high = mid - 1

        # If k is not found
        return False

# TC: O(log n) typically, O(n) worst case.
# SC: O(1).
