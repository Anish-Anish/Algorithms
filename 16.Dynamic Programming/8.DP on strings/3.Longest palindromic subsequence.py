"""
Longest palindromic subsequence

Given a string, Find the longest palindromic subsequence length in given string.

A palindrome is a sequence that reads the same backwards as forward.

A subsequence is a sequence that can be derived from another sequence by
deleting some or no elements without changing the order of the remaining
elements.

Example 1:
    Input: s = "eeeme"
    Output: 4
    Explanation: The longest palindromic subsequence is "eeee", which has a
        length of 4.

Example 2:
    Input: s = "annb"
    Output: 2
    Explanation: The longest palindromic subsequence is "nn", which has a length
        of 2.

Constraints:
    1 <= s.length <= 1000

Worked example:
    1. In "bbab", choose "bab" or "bbb".
    2. The full string is not a palindrome. The maximum length is 3.

Source:
https://takeuforward.org/practice/dsa/longest-palindromic-subsequence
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

    Related: Longest common substring.
    """

    # Function to calculate the length of
    # the Longest Palindromic Subsequence
    def func(self, s1, s2):
        n = len(s1)
        m = len(s2)

        # Declare a 2D DP array to store length of the LCS
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize first row and first column to 0
        for i in range(n + 1):
            dp[i][0] = 0
        for i in range(m + 1):
            dp[0][i] = 0

        # Fill in the DP array
        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):
                if s1[ind1 - 1] == s2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]
                else:
                    dp[ind1][ind2] = max(dp[ind1 - 1][ind2], dp[ind1][ind2 - 1])

        # The value at dp[n][m] contains length of the LCS
        return dp[n][m]

    # Function to calculate the length of
    # the Longest Palindromic Subsequence
    def longestPalinSubseq(self, s):
        # Store a reversed copy of the string
        t = s[::-1]

        # Call the LCS function to find the
        # length of the Longest Common Subsequence
        return self.func(s, t)

# TC: O(N*N).
# SC: O(N*N).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Longest common substring.
    """

    # Function to calculate the length of
    # the Longest Palindromic Subsequence
    def lcs(self, s1, s2):
        n = len(s1)
        m = len(s2)

        # Create two arrays to store the
        # previous and current rows of DP values
        prev = [0] * (m + 1)
        cur = [0] * (m + 1)

        # Base Case is covered as we have
        # initialized the prev and cur to 0.

        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):
                if s1[ind1 - 1] == s2[ind2 - 1]:
                    cur[ind2] = 1 + prev[ind2 - 1]
                else:
                    cur[ind2] = max(prev[ind2], cur[ind2 - 1])
            # Update the prev array with current values
            prev = cur[:]

        # The value at prev[m] contains length of LCS
        return prev[m]

    def longestPalinSubseq(self, s):
        # Store a reversed copy of the string
        t = s[::-1]

        # Call the LCS function to find the
        # length of the Longest Common Subsequence
        return self.lcs(s, t)

# TC: O(N*N).
# SC: O(N).
