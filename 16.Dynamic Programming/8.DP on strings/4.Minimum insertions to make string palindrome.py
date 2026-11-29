"""
Minimum insertions to make string palindrome

Given a string s, find the minimum number of insertions needed to make it a
palindrome. A palindrome is a sequence that reads the same backward as forward.
You can insert characters at any position in the string.

Example 1:
    Input: s = "abcaa"
    Output: 2
    Explanation: Insert 2 characters "c", and "b" to make "abcacba", which is a
        palindrome.

Example 2:
    Input: s = "ba"
    Output: 1
    Explanation: Insert "a" at the beginning to make "aba", which is a
        palindrome.

Constraints:
    1 <= s.length <= 1000,
    s consists of only lowercase English letters

Worked example:
    1. In "abca", keep a palindromic core of length 3 such as "aba".
    2. Insert b before the last a to obtain "abcba" with one insertion.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Dynamic Programming / DP on strings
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

    Related: Longest palindromic subsequence.
    """

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, s1, s2):
        n = len(s1)
        m = len(s2)

        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize the first row and first column to 0
        for i in range(n + 1):
            dp[i][0] = 0
        for i in range(m + 1):
            dp[0][i] = 0

        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):
                if s1[ind1 - 1] == s2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]
                else:
                    dp[ind1][ind2] = max(dp[ind1 - 1][ind2], dp[ind1][ind2 - 1])

        # Return the result
        return dp[n][m]

    # Function to calculate the length of
    # the Longest Palindromic Subsequence
    def longestPalindromeSubsequence(self, s):
        t = s[::-1]
        return self.lcs(s, t)

    # Function to calculate the minimum insertions
    # required to make a string palindrome
    def minInsertion(self, s):
        n = len(s)
        k = self.longestPalindromeSubsequence(s)

        # The minimum insertions required is the
        # difference between the string length and
        # its longest palindromic subsequence length
        return n - k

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

    Related: Longest palindromic subsequence.
    """

    # Function to calculate the length
    # of the Longest Common Subsequence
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

    # Function to calculate the length of
    # the Longest Palindromic Subsequence
    def longestPalindromeSubsequence(self, s):
        t = s[::-1]
        return self.lcs(s, t)

    # Function to calculate the minimum insertions
    # required to make a string palindrome
    def minInsertion(self, s):
        n = len(s)
        k = self.longestPalindromeSubsequence(s)

        # The minimum insertions required is the
        # difference between the string length and
        # its longest palindromic subsequence length
        return n - k

# TC: O(N*N).
# SC: O(N).
