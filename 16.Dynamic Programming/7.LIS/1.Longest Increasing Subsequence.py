"""
Longest Increasing Subsequence

Given an integer array nums, return the length of the longest strictly
increasing subsequence.

A subsequence is a sequence derived from an array by deleting some or no
elements without changing the order of the remaining elements. For example, [3,
6, 2, 7] is a subsequence of [0, 3, 1, 6, 2, 2, 7].

The task is to find the length of the longest subsequence in which every element
is greater than the previous one.

Example 1:
    Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
    Output: 4
    Explanation: The longest increasing subsequence is [2, 3, 7, 101], and its
        length is 4.

Example 2:
    Input: nums = [0, 1, 0, 3, 2, 3]
    Output: 4
    Explanation: The longest increasing subsequence is [0, 1, 2, 3], and its
        length is 4

Constraints:
    1 <= nums.length <= 10^5
    -10^6 <= nums[i] <= 10^6

Worked example:
    1. In [3, 1, 2, 5], choose 1 followed by 2 and 5.
    2. No four-element increasing subsequence exists, so the length is 3.

Source:
https://takeuforward.org/practice/dsa/longest-increasing-subsequence
"""

# =====================================================
# Memoization (1):
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization1:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Print Longest Increasing Subsequence.
    """

    # Helper function to find the length of LIS
    def func(self, i, prevInd, arr):

        # base case
        if i == len(arr) - 1:
            if prevInd == -1 or arr[prevInd] < arr[i]:
                return 1
            return 0

        # Not Take case
        notTake = self.func(i + 1, prevInd, arr)

        take = 0  # Take case

        # If no element is chosen till now
        if prevInd == -1:
            take = self.func(i + 1, i, arr) + 1

        # Else the current element can be
        # taken if it is strictly increasing
        elif arr[i] > arr[prevInd]:
            take = self.func(i + 1, i, arr) + 1

        # Return the maximum length obtained from both cases
        return max(take, notTake)

    # Function to find the longest increasing
    # subsequence in the given array
    def LIS(self, nums):
        return self.func(0, -1, nums)

# TC: O(2N).
# SC: O(N).

# =====================================================
# Memoization (2):
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization2:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Print Longest Increasing Subsequence.
    """

    # Helper function to find the length of LIS
    def func(self, i, prevInd, arr, dp):

        # base case
        if i == len(arr) - 1:
            if prevInd == -1 or arr[prevInd] < arr[i]:
                return 1
            return 0

        # If subproblem is already calculated
        if dp[i][prevInd + 1] != -1:
            return dp[i][prevInd + 1]

        # Not Take case
        notTake = self.func(i + 1, prevInd, arr, dp)

        take = 0  # Take case

        # If no element is chosen till now
        if prevInd == -1:
            take = self.func(i + 1, i, arr, dp) + 1

        # Else the current element can be
        # taken if it is strictly increasing
        elif arr[i] > arr[prevInd]:
            take = self.func(i + 1, i, arr, dp) + 1

        # Return the maximum length obtained from both cases
        dp[i][prevInd + 1] = max(take, notTake)
        return dp[i][prevInd + 1]

    # Function to find the longest increasing
    # subsequence in the given array
    def LIS(self, nums):
        n = len(nums)

        # DP array
        dp = [[-1] * (n + 1) for _ in range(n)]

        return self.func(0, -1, nums, dp)

# TC: O(2N).
# SC: O(N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Print Longest Increasing Subsequence.
    """

    # Function to find the longest increasing
    # subsequence in the given array
    def LIS(self, nums):
        n = len(nums)

        # DP array
        dp = [[0] * (n + 1) for _ in range(n + 1)]

        # Fill the DP table
        for i in range(n - 1, -1, -1):
            for prevInd in range(i - 1, -2, -1):
                # Not Take case
                notTake = dp[i + 1][prevInd + 1]

                # Take case
                take = 0

                # Check for the Take case
                if prevInd == -1 or nums[i] > nums[prevInd]:
                    take = dp[i + 1][i + 1] + 1

                # Store the maximum of the two cases
                dp[i][prevInd + 1] = max(take, notTake)

        # Return the stored result
        return dp[0][0]

# TC: O(N^2).
# SC: O(N^2).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class SolutionSpaceOptimization:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Print Longest Increasing Subsequence.
    """

    # Function to find the longest increasing
    # subsequence in the given array
    def LIS(self, nums):
        n = len(nums)

        # Arrays for computation
        next = [0] * (n + 1)
        curr = [0] * (n + 1)

        # Fill the arrays
        for i in range(n - 1, -1, -1):
            for prevInd in range(i - 1, -2, -1):
                # Not Take case
                notTake = next[prevInd + 1]

                # Take case
                take = 0

                # Check for the Take case
                if prevInd == -1 or nums[i] > nums[prevInd]:
                    take = next[i + 1] + 1

                # Store the maximum of the two cases
                curr[prevInd + 1] = max(take, notTake)

            next = curr[:]

        # Return the stored result
        return next[0]

# TC: O(N^2).
# SC: O(N).

# =====================================================
# Binary Search:
# Approach: Track the best increasing subsequences by their final values.
# Pattern: A smaller tail leaves more room for extending a subsequence of the.


class Solution:
    """
    Steps:
    - Track the best increasing subsequences by their final values.
    - A smaller tail leaves more room for extending a subsequence of the same
      length.

    Related: Print Longest Increasing Subsequence.
    """

    # Function to find the longest increasing
    # subsequence in the given array
    def LIS(self, nums):
        n = len(nums)

        # Arrays for computation
        next = [0] * (n + 1)
        curr = [0] * (n + 1)

        # Fill the arrays
        for i in range(n - 1, -1, -1):
            for prevInd in range(i - 1, -2, -1):
                # Not Take case
                notTake = next[prevInd + 1]

                # Take case
                take = 0

                # Check for the Take case
                if prevInd == -1 or nums[i] > nums[prevInd]:
                    take = next[i + 1] + 1

                # Store the maximum of the two cases
                curr[prevInd + 1] = max(take, notTake)

            next = curr[:]

        # Return the stored result
        return next[0]

# TC: O(N^2).
# SC: O(N).
