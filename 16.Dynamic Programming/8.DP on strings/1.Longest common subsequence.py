"""
Longest common subsequence

Given two strings str1 and str2, find the length of their longest common
subsequence.

A subsequence is a sequence that appears in the same relative order but not
necessarily contiguous and a common subsequence of two strings is a subsequence
that is common to both strings.

Example 1:
    Input: str1 = "bdefg", str2 = "bfg"
    Output: 3
    Explanation: The longest common subsequence is "bfg", which has a length of
        3.

Example 2:
    Input: str1 = "mnop", str2 = "mnq"
    Output: 2
    Explanation: The longest common subsequence is "mn", which has a length of
        2.

Constraints:
    n=str1.length
    m=str2.length
    1<= n, m <=10^3
    str1 and str2 are in lowercase alphabet

Worked example:
    1. For "abc" and "acd", the ordered common letters are "ac".
    2. Their longest common subsequence has length 2.

Source:
https://takeuforward.org/practice/dsa/longest-common-subsequence
"""

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Longest common substring.
    """

    # Function to find the length of the
    # Longest Common Subsequence (LCS)
    def func(self, s1, s2, ind1, ind2):
        # Base case
        if ind1 < 0 or ind2 < 0:
            return 0

        # If the characters at the current
        # indices match, increment the LCS length
        if s1[ind1] == s2[ind2]:
            return 1 + self.func(s1, s2, ind1 - 1, ind2 - 1)
        else:
            return (
                max(self.func(s1, s2, ind1, ind2 - 1), self.func(s1, s2, ind1 -
                1, ind2))
            )

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Return the result
        return self.func(str1, str2, n - 1, m - 1)

# SC: O(N+M).

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Longest common substring.
    """

    # Function to find the length of the
    # Longest Common Subsequence (LCS)
    def func(self, s1, s2, ind1, ind2, dp):
        # Base case
        if ind1 < 0 or ind2 < 0:
            return 0

        # If the result for this pair of indices
        # is already calculated, return it
        if dp[ind1][ind2] != -1:
            return dp[ind1][ind2]

        # If the characters at the current
        # indices match, increment the LCS length
        if s1[ind1] == s2[ind2]:
            dp[ind1][ind2] = 1 + self.func(s1, s2, ind1 - 1, ind2 - 1, dp)
        else:
            dp[ind1][ind2] = (
                max(self.func(s1, s2, ind1, ind2 - 1, dp), self.func(s1, s2,
                ind1 - 1, ind2, dp))
            )
        return dp[ind1][ind2]

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, str1, str2):
        n = len(str1)
        m = len(str2)

        dp = [[-1] * m for _ in range(n)]
        # Return the result
        return self.func(str1, str2, n - 1, m - 1, dp)

# TC: O(N*M).
# SC: O(N*M).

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

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, str1, str2):
        n = len(str1)
        m = len(str2)

        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize the base cases
        for i in range(n + 1):
            dp[i][0] = 0
        for i in range(m + 1):
            dp[0][i] = 0

        # Fill in the DP table to calculate length of LCS
        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):

                # Characters match, increment LCS length
                if str1[ind1 - 1] == str2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]

                else:
                    dp[ind1][ind2] = max(dp[ind1 - 1][ind2], dp[ind1][ind2 - 1])

        # Return the length of Longest Common Subsequence
        return dp[n][m]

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

    Related: Longest common substring.
    """

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Initialize two lists to store the
        # current and previous rows of the DP table
        prev = [0] * (m + 1)
        cur = [0] * (m + 1)

        # Base case is covered as we have initialized
        # the prev and cur lists to 0.

        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):

                # Characters match, increment LCS length
                if str1[ind1 - 1] == str2[ind2 - 1]:
                    cur[ind2] = 1 + prev[ind2 - 1]
                else:
                    cur[ind2] = max(prev[ind2], cur[ind2 - 1])
            # Update the previous row with the current row
            prev = cur[:]

        # Return the length of Longest Common Subsequence
        return prev[m]

# TC: O(N*M).
# SC: O(M).
