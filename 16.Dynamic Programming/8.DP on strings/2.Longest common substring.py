"""
Longest common substring

Given two strings str1 and str2, find the length of their longest common
substring.

A substring is a contiguous sequence of characters within a string.

Example 1:
    Input: str1 = "abcde", str2 = "abfce"
    Output: 2
    Explanation: The longest common substring is "ab", which has a length of 2.

Example 2:
    Input: str1 = "abcdxyz", str2 = "xyzabcd"
    Output: 4
    Explanation: The longest common substring is "abcd", which has a length of
        4.

Constraints:
    n=str1.length
    m=str2.length
    1<= n, m <=10^3
    str1 and str2 are in lowercase alphabet

Worked example:
    1. For "abc" and "xbc", the matching suffix "bc" extends through both b and
       c.
    2. The longest common substring has length 2.

Source:
https://takeuforward.org/practice/dsa/longest-common-substring
"""

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Longest common subsequence.
    """

    # Function to find the length of
    # the Longest Common Substring (LCS)
    def longestCommonSubstr(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Initialize a 2D DP table with dimensions
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize the answer variable
        ans = 0

        for i in range(1, n + 1):
            for j in range(1, m + 1):
                # Characters match, increment substring length
                if str1[i - 1] == str2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]

                    # Update the maximum substring
                    # length found so far
                    ans = max(ans, dp[i][j])
                else:
                    # Characters don't match,
                    # substring length becomes 0
                    dp[i][j] = 0

        # Return the length of Longest Common Substring
        return ans

# TC: O(N*M).
# SC: O(N*M).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Longest common subsequence.
    """

    # Function to find the length of
    # the Longest Common Substring (LCS)
    def longestCommonSubstr(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Initialize two lists to store
        # previous and current row values
        prev = [0] * (m + 1)
        cur = [0] * (m + 1)

        # Initialize the answer variable to
        # store the maximum LCS length found
        ans = 0

        # Loop through both strings
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                # Characters match, increment substring length
                if str1[i - 1] == str2[j - 1]:
                    val = 1 + prev[j - 1]
                    cur[j] = val

                    # Update the maximum substring
                    # length found so far
                    ans = max(ans, val)
                else:
                    # Characters don't match,
                    # substring length becomes 0
                    cur[j] = 0

            # Update the previous row with
            # the values of the current row
            prev[:] = cur[:]

        # Return the length of Longest Common Substring
        return ans

# TC: O(N*M).
# SC: O(M).
