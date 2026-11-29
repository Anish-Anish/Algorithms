"""
Largest Divisible Subset

Given an array nums of positive integers, the task is to find the largest subset
such that every pair (a, b) of elements in the subset satisfies a % b == 0 or b
% a == 0.

Return the subset in any order. If there are multiple solutions, return any one
of them.

Note: As there can be multiple correct answers, the compiler returns 1 if the
answer is valid, else 0.

Example 1:
    Input: nums = [3, 5, 10, 20]
    Output: [5, 10, 20]
    Explanation:
        The subset [5, 10, 20] satisfies the divisibility condition: 10 % 5 == 0
        and 20 % 10 == 0.

Example 2:
    Input: nums = [16, 8, 2, 4, 32]
    Output: [2, 4, 8, 16, 32]
    Explanation:
        The entire array forms a divisible subset since 32 % 16 == 0, 16 % 8 ==
        0, and so on.

Constraints:
    1 <= nums.length <= 10^3
    1 <= nums[i] <= 10^6

Worked example:
    1. From [1, 2, 3, 4], 2 divides 4 and 1 divides both.
    2. The chain [1, 2, 4] is a largest divisible subset.

Source:
https://takeuforward.org/practice/dsa/largest-divisible-subset
"""

# =====================================================
# Solution:
# Approach: Sort and extend divisible predecessor chains.
# Pattern: Ascending order turns pairwise divisibility into a chain condition.


class Solution:
    """
    Steps:
    - Sort the Array: Sort input in ascending order to transform the problem
      into finding the longest divisible chain.
    - Dp[i] = length of longest divisible subset ending at index i (initially
      1).
    - Parent[i] = previous element in optimal subset (initially i).

    Related: Print Longest Increasing Subsequence.
    """

    # Function to find the largest divisble subset
    def largestDivisibleSubset(self, nums):
        n = len(nums)  # Size of the array

        nums.sort()

        ans = []  # To store the LDS

        dp = [1] * n  # DP array
        parent = [0] * n  # Array to keep record of the parent

        # To store the index of last element in the LDS
        lastIndex = 0

        # To store the length of LDS
        maxLen = 0

        # Computing the DP array
        for i in range(n):
            parent[i] = i  # Assign the parent to itself

            # For each previous index
            for prevInd in range(i):

                # If the element at index i can be included in the LDS ending at
                # index j
                if nums[i] % nums[prevInd] == 0 and dp[i] < dp[prevInd] + 1:
                    dp[i] = dp[prevInd] + 1  # Update the DP value
                    parent[i] = prevInd  # Store the parent

            # If a longer LDS is found, update the values
            if dp[i] > maxLen:
                lastIndex = i
                maxLen = dp[i]

        # Backtracking
        i = lastIndex

        # Until we reach an index which is its own parent
        while parent[i] != i:
            ans.append(nums[i])  # Add the element at current index
            i = parent[i]

        ans.append(nums[i])  # Adding the last element

        # Return the computed result
        return ans

# TC: O(N^2).
# SC: O(N).
