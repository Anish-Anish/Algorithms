"""
Print Longest Increasing Subsequence

Given an array of n integers arr, return the Longest Increasing Subsequence
(LIS) that is Index-wise Lexicographically Smallest.

The Longest Increasing Subsequence (LIS) is the longest subsequence where all
elements are in strictly increasing order.

A subsequence A1 is Index-wise Lexicographically Smaller than another
subsequence A2 if, at the first position where A1 and A2 differ, the element in
A1 appears earlier in the array arr than corresponding element in S2.

Your task is to return the LIS that is Index-wise Lexicographically Smallest
from the given array.

Example 1:
    Input: arr = [10, 22, 9, 33, 21, 50, 41, 60, 80]
    Output: [10, 22, 33, 50, 60, 80]
    Explanation: The LIS is [10, 22, 33, 41, 60, 80] and it is the index-wise
        lexicographically smallest.

Example 2:
    Input: arr = [1, 3, 2, 4, 6, 5]
    Output: [1, 3, 4, 6]
    Explanation: Possible LIS sequences are [1, 3, 4, 6] and [1, 2, 4, 6]. Since
        [1, 3, 4, 6] is Index-wise Lexicographically Smaller, it is the result.

Constraints:
    1 <= arr.length <= 10^3
    -10^6 <= arr[i] <= 10^6

Worked example:
    1. From [3, 1, 2, 5], the best sequence ending at 5 follows 2, then 1 when
       traced back.
    2. Reverse that chain to return [1, 2, 5].

Source:
https://takeuforward.org/practice/dsa/print-longest-increasing-subsequence
"""

# =====================================================
# Solution:
# Approach: Store predecessor choices and trace back a longest sequence.
# Pattern: Keep parent information when the requested output is the sequence.


class Solution:
    """
    Steps:
    - Initialize tracking structures to store the length of the longest
      subsequence ending at each position and to remember the previous index for
      reconstruction.
    - Iterate through the array, and for each element, check all previous
      elements to see if it can extend an increasing subsequence. If yes, update
      the length and store the previous index.
    - In case of a tie in lengths, choose the smaller index value for the
      previous index to get the index-wise lexicographically smallest LIS.

    Related: Longest Increasing Subsequence.
    """

    def longestIncreasingSubsequence(self, arr):
        n = len(arr)  # Size of the array

        ans = []  # To store the LIS
        dp = [1] * n  # DP array
        parent = [0] * n  # Array to keep record of the parent

        # To store the index of last element in the LIS
        lastIndex = 0

        # To store the length of LIS
        maxLen = 0

        # Computing the DP array
        for i in range(n):
            parent[i] = i  # Assign the parent to itself

            # For each previous index
            for prevInd in range(i):

                # If the element at index i can be
                # included in the LIS ending at index j
                if arr[prevInd] < arr[i]:
                    # If a longer LIS is found
                    if dp[i] < dp[prevInd] + 1:
                        dp[i] = dp[prevInd] + 1  # Update the DP value
                        parent[i] = prevInd  # Store the parent

                    # Else if same length LIS is found, choose the earlier index
                    elif dp[i] == dp[prevInd] + 1 and prevInd < parent[i]:
                        parent[i] = prevInd

            # If a longer LIS is found, update the values
            if dp[i] > maxLen:
                lastIndex = i
                maxLen = dp[i]

        # Backtracking
        i = lastIndex

        # Until we reach an index which is its own parent
        while parent[i] != i:
            ans.append(arr[i])  # Add the element at current index
            i = parent[i]
        ans.append(arr[i])  # Adding the last element

        # Reverse to get the LIS
        ans.reverse()

        # Return the computed result
        return ans

# TC: O(N^2).
# SC: O(N).
