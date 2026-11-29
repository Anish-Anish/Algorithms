"""
Number of Longest Increasing Subsequences

Given an integer array nums, find the number of Longest Increasing Subsequences
(LIS) in the array.

Example 1:
    Input: nums = [1, 3, 5, 4, 7]
    Output: 2
    Explanation: There are two LIS of length 4:
        [1, 3, 4, 7]
        [1, 3, 5, 7].

Example 2:
    Input: nums = [2, 2, 2, 2, 2]
    Output: 5
    Explanation: All elements are the same, so every single element can form an
        LIS of length 1. There are 5 such subsequences.

Constraints:
    1 <= nums.length <= 10^3
    -10^6 <= nums[i] <= 10^6

Worked example:
    1. In [1, 3, 2, 4], both [1, 3, 4] and [1, 2, 4] have longest length 3.
    2. Return 2.

Source:
https://takeuforward.org/practice/dsa/number-of-longest-increasing-subsequences
"""

# =====================================================
# Solution:
# Approach: Track the longest length and the number of ways to reach it.
# Pattern: A tied transition adds counts, while an improvement replaces the old


class Solution:
    """
    Steps:
    - Initialize two arrays to track the length of the longest increasing
      subsequence ending at each index and the number of such sequences.
    - Traverse the array, and for each element, check all previous elements to
      build possible increasing subsequences.
    - Update the length and count for each position.

    Related: Longest Bitonic Subsequence.
    """

    # Function to count the number of LIS
    # present in the given array
    def numberOfLIS(self, nums):
        n = len(nums)  # Size of the array

        ans = 0  # To store the result
        maxLen = 0  # To store the length of longest LIS

        dp = [1] * n  # DP table
        count = [1] * n  # To store the count

        # Filling up the DP table
        for ind in range(n):
            for prevInd in range(ind):

                # If the element at index i can be
                # included in the LIS ending at index j
                if nums[prevInd] < nums[ind]:

                    # If a longer LIS is found, update the values
                    if dp[prevInd] + 1 > dp[ind]:
                        dp[ind] = dp[prevInd] + 1
                        count[ind] = count[prevInd]

                    # Else if a new way is found to form the LIS
                    elif dp[prevInd] + 1 == dp[ind]:
                        count[ind] += count[prevInd]

            # Store the maximum length
            maxLen = max(maxLen, dp[ind])

        # Traverse the count array
        for i in range(n):
            # Count the longest LIS
            if dp[i] == maxLen:
                ans += count[i]

        return ans  # Return the result

# TC: O(N^2).
# SC: O(N).
