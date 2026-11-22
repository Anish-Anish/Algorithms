"""
Single element in sorted array

Given an array nums sorted in non-decreasing order. Every number in the array
except one appears twice. Find the single number in the array.

Example 1:
    Input: nums = [1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6]
    Output: 4
    Explanation:
        Only the number 4 appears once in the array.

Example 2:
    Input: nums = [1, 1, 3, 5, 5]
    Output: 3
    Explanation:
        Only the number 3 appears once in the array.

Constraints:
    n == nums.length
    1 <= n <= 10^4
    -10^4 <= nums[i] <= 10^4

Worked example:
    1. In [1, 1, 2, 2, 3, 4, 4], mid index 3 is paired with index 2.
    2. That pair starts at an even index, so look right. Index 4 holds the
       singleton 3.

Source: https://takeuforward.org/practice/dsa/single-element-in-sorted-array
"""

# =====================================================
# Brute I:
# Approach: Linear scan with neighbor comparisons.
# Pattern: Adjacent pairs match; only the singleton has no matching neighbor.


class SolutionBruteI:
    """
    Steps:
    - Check whether each value differs from its existing neighbors.
    - Return the unmatched value, with a boundary check at each end.

    Related: Find minimum in Rotated Sorted Array.
    """

    # Function to find the single non
    # duplicate element in a sorted array
    def singleNonDuplicate(self, nums):
        n = len(nums)  # Size of the array.

        # If array has only one element
        # return it immediately.
        if n == 1:
            return nums[0]

        # Traverse through the array to find
        # the single non-duplicate element.
        for i in range(n):
            # Check for the first index.
            if i == 0:
                if nums[i] != nums[i + 1]:
                    return nums[i]
            # Check for the last index.
            elif i == n - 1:
                if nums[i] != nums[i - 1]:
                    return nums[i]
            # Check for any other index.
            else:
                if nums[i] != nums[i - 1] and nums[i] != nums[i + 1]:
                    return nums[i]

        # Dummy return statement,
        # should never reach here.
        return -1

# TC: O(n).
# SC: O(1).

# =====================================================
# Brute II:
# Approach: XOR all values in one pass.
# Pattern: Every pair cancels under XOR, leaving the singleton.


class SolutionBruteII:
    """
    Steps:
    - Start the accumulator at zero and XOR each value into it.
    - Return the remaining value after all pairs cancel.

    Related: Find minimum in Rotated Sorted Array.
    """

    # Function to find the single non
    # duplicate element in a sorted array
    def singleNonDuplicate(self, nums):
        n = len(nums)  # Size of the array.

        # XOR all the elements to find
        # the single non-duplicate element.
        ans = 0
        for num in nums:
            ans ^= num

        # Return the single non
        # duplicate element found.
        return ans

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search using the parity of paired indices.
# Pattern: Pairs start at even indices before the singleton and odd ones after.


class Solution:
    """
    Steps:
    - Check the endpoints and test whether the midpoint is unpaired.
    - If pairing at the midpoint follows the normal parity, move right; else
      move left.

    Related: Find minimum in Rotated Sorted Array.
    """

    # Function to find the single non
    # duplicate element in a sorted array
    def singleNonDuplicate(self, nums):
        n = len(nums) # Size of the array.

        # Edge cases:
        if n == 1:
            return nums[0]
        if nums[0] != nums[1]:
            return nums[0]
        if nums[n - 1] != nums[n - 2]:
            return nums[n - 1]

        low, high = 1, n - 2
        while low <= high:
            mid = (low + high) // 2

            # If nums[mid] is the single element:
            if nums[mid] != nums[mid + 1] and nums[mid] != nums[mid - 1]:
                return nums[mid]

            # We are in the left part:
            if (
                (mid % 2 == 1 and nums[mid] == nums[mid - 1])
                or (mid % 2 == 0 and nums[mid] == nums[mid + 1])
            ):
                # Eliminate the left half:
                low = mid + 1
            # We are in the right part:
            else:
                # Eliminate the right half:
                high = mid - 1

        # Dummy return statement:
        return -1

# TC: O(log n).
# SC: O(1).
