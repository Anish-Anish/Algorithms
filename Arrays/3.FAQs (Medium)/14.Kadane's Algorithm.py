"""
Kadane's Algorithm

Given an integer array nums, find the subarray with the largest sum and return
the sum of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
    Input: nums = [2, 3, 5, -2, 7, -4]
    Output: 15
    Explanation:
        The subarray from index 0 to index 4 has the largest sum = 15

Example 2:
    Input: nums = [-2, -3, -7, -2, -10, -4]
    Output: -2
    Explanation:
        The element on index 0 or index 3 make up the largest sum when taken as
        a subarray

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
"""

from typing import List

# =====================================================
# Brute:
# Approach: Three nested loops: pick bounds and recompute the sum.
# Pattern: For small n, check each contiguous interval directly.


class SolutionBrute:
    """
    Steps:
    - Iterate in the array lets say i, this variable will select every possible
      starting index of the subarray. The possible starting indices can vary
      from index 0 to index n-1(n = size of the array).
    - Inside the loop, run another loop(say j) that will signify the ending
      index of the subarray. For every subarray starting from the index i, the
      possible ending index can vary from index i to n-1(n = size of the array).
    - After that for each subarray starting from index i and ending at index j,
      iterate again to calculate the sum of all the elements(of that particular
      subarray). Use a max variable to store the maximum sum so far and finally,
      return the max variable.

    Related: Maximum Product Subarray in an Array.
    """

    # Function to find maximum sum of subarrays
    def maxSubArray(self, nums: list[int]) -> int:

        # Initialize maximum sum with
        # the smallest possible integer
        maxi = float('-inf')

        # Iterate over each starting index of subarrays
        for i in range(len(nums)):

            # Iterate over each ending index
            # of subarrays starting from i
            for j in range(i, len(nums)):

                # Variable to store the sum
                # of the current subarray
                sum = 0

                # Calculate the sum of subarray nums[i...j]
                for k in range(i, j + 1):
                    sum += nums[k]

                # Update maxi with the maximum of itscurrent
                # value and the sum of the current subarray
                maxi = max(maxi, sum)

        # Return the maximum subarray sum found
        return maxi

# TC: O(N3), where N is the size of the array. Using three nested loops, each
#     running approximately N times.
# SC: O(1) no extra space used.

# =====================================================
# Better:
# Approach: Two nested loops with a running sum for each start.
# Pattern: Extending a fixed start changes the sum by just one term.


class SolutionBetter:
    """
    Steps:
    - Iterate in the array lets say i to select every possible starting index of
      the subarray. The possible starting indices can vary from index 0 to index
      n-1(n is the array size).
    - Inside the loop, iterate again lets say j that will signify the ending
      index as well as the current element of the subarray. For every subarray
      starting from index i, the possible ending index can vary from index i to
      n-1(n is size of the array).
    - Inside loop j, keep adding the current element to the sum of the previous
      subarray. Among all the sums, the maximum one will be the answer and
      return it.

    Related: Maximum Product Subarray in an Array.
    """

    # Function to find maximum sum of subarrays
    def maxSubArray(self, nums: List[int]) -> int:

        # Initialize maximum sum with
        # the smallest possible integer
        maxi = float('-inf')

        # Iterate over each starting index of subarrays
        for i in range(len(nums)):

            # Variable to store the sum
            # of the current subarray
            sum = 0

            # Iterate over each ending index
            # of subarrays starting from i
            for j in range(i, len(nums)):

                # Add the current element nums[j] to
                # the sum i.e. sum of nums[i...j-1]
                sum += nums[j]

                # Update maxi with the maximum of its current
                # value and the sum of the current subarray
                maxi = max(maxi, sum)

        # Return the maximum subarray sum found
        return maxi

# TC: O(N2), for using two nested loops, each running approximately N times,
#     here N is the size of the array.
# SC: O(1) for not using any extra space.

# =====================================================
# Optimal:
# Approach: Kadane's algorithm: reset a negative running sum.
# Pattern: A negative prefix only lowers the sum of any extension.


class Solution:
    """
    Steps:
    - Iterate in the array using a variable i & while iterating add the elements
      to the sum variable and consider the maximum one.
    - If at any point the sum becomes negative, reset the sum to 0 as that will
      be not considered as a part of our answer. Finally, return the maximum
      sum.

    Related: Maximum Product Subarray in an Array.
    """

    # Function to find maximum sum of subarrays
    def maxSubArray(self, nums: List[int]) -> int:

        # maximum sum
        maxi = float('-inf')

        # current sum of subarray
        sum = 0

        # Iterate through the array
        for i in range(len(nums)):

            # Add current element to the sum
            sum += nums[i]

            # Update maxi if current sum is greater
            if sum > maxi:
                maxi = sum

            # Reset sum to 0 if it becomes negative
            if sum < 0:
                sum = 0

        # Return the maximum subarray sum found
        return maxi

# TC: O(N) for single traversal, here N is the size of the array.
# SC: O(1), for not using any extra space.
