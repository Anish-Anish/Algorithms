"""
Longest Bitonic Subsequence

Given an array arr of n integers, the task is to find the length of the longest
bitonic sequence. A sequence is considered bitonic if it is strictly increasing,
strictly decreasing, or strictly increases and then strictly decreases.. The
sequence does not have to be contiguous.

Example 1:
    Input: arr = [5, 1, 4, 2, 3, 6, 8, 7]
    Output: 6
    Explanation: The longest bitonic sequence is [1, 2, 3, 6, 8, 7] with length
        6.

Example 2:
    Input: arr = [10, 20, 30, 40, 50, 40, 30, 20]
    Output: 8
    Explanation: The entire array is bitonic, increasing up to 50 and then
        decreasing.

Constraints:
    1 <= arr.length <= 10^3
    -10^6<= arr[i] <= 10^6

Worked example:
    1. In [1, 3, 2], rise from 1 to 3, then fall from 3 to 2.
    2. The peak 3 joins the two parts into length 3.

Source:
https://takeuforward.org/practice/dsa/longest-bitonic-subsequence
"""

# =====================================================
# Solution:
# Approach: Combine increasing and decreasing lengths around each peak.
# Pattern: A bitonic sequence splits into two constrained sequences at its.


class Solution:
    """
    Steps:
    - Find the length of the Longest Increasing Subsequence (LIS) ending at each
      element by checking all previous elements.
    - Find the length of the Longest Decreasing Subsequence (LDS) starting at
      each element by checking all subsequent elements.
    - Combine LIS and LDS lengths at each element to get the length of the
      bitonic subsequence passing through that element.

    Related: Longest String Chain.
    """

    def LongestBitonicSequence(self, arr):
        n = len(arr)  # Size of the array

        # LIS_dp[i] stores the length of LIS ending at index i
        LIS_dp = [1] * n

        # To store the length of longest bitonic sequence
        maxLen = 0

        # Computing the LIS DP array
        for i in range(n):
            # For each previous index
            for prev in range(i):
                # If the element at index i can be
                # included in the LIS ending at prev index
                if arr[prev] < arr[i] and LIS_dp[i] < LIS_dp[prev] + 1:
                    LIS_dp[i] = LIS_dp[prev] + 1  # Update the DP value

        # LDS_dp[i] stores the length of LDS starting from index i
        LDS_dp = [1] * n

        # Computing the LDS DP array
        for i in range(n-1, -1, -1):
            # For each previous index
            for prev in range(n-1, i, -1):
                # If the element at index i can be
                # included in the LIS ending at prev index
                if arr[prev] < arr[i] and LDS_dp[i] < LDS_dp[prev] + 1:
                    LDS_dp[i] = LDS_dp[prev] + 1  # Update the DP value

            # Update the maximum possible length of Longest Bitonic Sequence
            maxLen = max(maxLen,LIS_dp[i] + LDS_dp[i] - 1)

        return maxLen

# TC: O(N^2).
# SC: O(N).
