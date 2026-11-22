"""
Largest Subarray with Sum 0

You are given an integer array arr of size n which contains both positive and
negative integers. Your task is to find the length of the longest contiguous
subarray with sum equal to 0.

Return the length of such a subarray. If no such subarray exists, return 0.

Example 1:
    Input: arr = [15, -2, 2, -8, 1, 7, 10, 23]
    Output: 5
    Explanation:
        The subarray [-2, 2, -8, 1, 7] sums up to 0 and has the maximum length
        among all such subarrays.

Example 2:
    Input: arr = [2, 10, 4]
    Output: 0
    Explanation:
        There is no subarray whose elements sum to 0.

Constraints:
    1 <= arr.length <= 10^6
    -10^3 <= arr[i] <= 10^3 for each valid index i

Worked example:
    1. Take arr = [2, 3, -3, 1, -1, 4]. The prefixes are 2, 5, 2, 3, 2, 6.
    2. Prefix 2 first appears at index 0. It repeats at index 2 for length 2.
    3. It repeats again at index 4, so indices 1 through 4 sum to 0.
    4. Keep the first index: [3, -3, 1, -1] gives the longest length, 4.

Source: https://takeuforward.org/practice/dsa/largest-subarray-with-sum-0
"""

# =====================================================
# Brute:
# Approach: Two nested loops with a running sum.
# Pattern: For each fixed start, extend the end with one addition.


class SolutionBrute:
    """
    Steps:
    - Fix a start index and reset the sum.
    - Advance the end index and add the next element.
    - Whenever the sum is zero, check whether the length is a new maximum.

    Related: Longest subarray with sum K.
    """

    # Method to find the maximum length subarray with sum zero
    def maxLen(self, arr):
        n = len(arr)
        maxLength = 0

        # Loop over all subarrays
        for start in range(n):
            sum = 0
            for end in range(start, n):
                sum += arr[end]  # Compute the sum of the subarray

                # Check if the sum is zero
                if sum == 0:
                    # Update max length if needed
                    maxLength = max(maxLength, end - start + 1)

        return maxLength  # Return the maximum length of subarray with sum zero

# TC: O(n^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Prefix sum + hash map of earliest indices.
# Pattern: Equal prefix sums enclose a zero-sum range; keep the earliest.


class Solution:
    """
    Steps:
    - Track the running sum and its first occurrence.
    - A running sum of zero makes the whole prefix a candidate.
    - For a repeated sum, use the distance to its earliest index.

    Related: Longest subarray with sum K.
    """

    # Method to find the maximum length subarray with sum zero using prefix sum
    # and hash map
    def maxLen(self, arr):
        sumMap = {}  # Map to store first occurrence of cumulative sum
        maxLength = 0
        sum = 0

        # Traverse the array
        for i in range(len(arr)):
            sum += arr[i]  # Compute the running sum

            # If sum is zero, the subarray from index 0 to i has sum 0
            if sum == 0:
                maxLength = i + 1
            # If the sum has been seen before, update maxLength
            elif sum in sumMap:
                maxLength = max(maxLength, i - sumMap[sum])
            else:
                # Store the first occurrence of the cumulative sum
                sumMap[sum] = i

        return maxLength  # Return the maximum length of subarray with sum zero

# TC: O(n) average case.
# SC: O(n).
