"""
Distinct subsequences

Given two strings s and t, return the number of distinct subsequences of s that
equal t.

A subsequence of a string is a new string generated from the original string
with some characters (can be none) deleted without changing the relative order
of the remaining characters. For example, "ace" is a subsequence of "abcde"
while "aec" is not.

The task is to count how many different ways we can form t from s by deleting
some (or no) characters from s. Return the result modulo 10^9+7.

Example 1:
    Input: s = "axbxax", t = "axa"
    Output: 2
    Explanation: In the string "axbxax", there are two distinct subsequences
        "axa":
        (a)(x)bx(a)x
        (a)xb(x)(a)x

Example 2:
    Input: s = "babgbag", t = "bag"
    Output: 5
    Explanation: In the string "babgbag", there are five distinct subsequences
        "bag":
        (ba)(b)(ga)(g)
        (ba)(bg)(ag)
        (bab)(ga)(g)
        (bab)(g)(ag)
        (babg)(a)(g)

Constraints:
    1 <= s.length, t.length <= 1000

Worked example:
    1. To form "aa" from "aaa", choose any two of the three positions.
    2. There are 3 distinct ways.

Source:
https://takeuforward.org/practice/dsa/distinct-subsequences
"""

s1 = "babgbag"

s2 = "bag"

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Shortest common supersequence.
    """

    prime = 10**9 + 7
    # Function to count the number of
    # distinct subsequences of s2 in s1
    def countUtil(self, s1, s2, ind1, ind2):
        # If s2 has been completely matched,
        # return 1 (found a valid subsequence)
        if ind2 < 0:
            return 1

        # If the result for this state has
        # already been calculated, return it
        if ind1 < 0:
            return 0

        result = 0

        # If the characters match, consider two options:
        # either leave one character in s1 and s2 or leave
        # one character in s1 and continue matching s2
        if s1[ind1] == s2[ind2]:
            leaveOne = self.countUtil(s1, s2, ind1 - 1, ind2 - 1)
            stay = self.countUtil(s1, s2, ind1 - 1, ind2)

            result = (leaveOne + stay) % self.prime
        else:
            # If characters don't match, just leave
            # one character in s1 and continue matching s2
            result = self.countUtil(s1, s2, ind1 - 1, ind2)

        # Return the result
        return result

    # Function to count the number of
    # distinct subsequences of s in t
    def distinctSubsequences(self, s, t):
        lt = len(s)
        ls = len(t)
        return self.countUtil(s, t, lt - 1, ls - 1)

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

    Related: Shortest common supersequence.
    """

    prime = 10**9 + 7
    # Function to count the number of
    # distinct subsequences of s2 in s1
    def countUtil(self, s1, s2, ind1, ind2, dp):
        # If s2 has been completely matched,
        # return 1 (found a valid subsequence)
        if ind2 < 0:
            return 1

        # If the result for this state has
        # already been calculated, return it
        if ind1 < 0:
            return 0

        # If the result for this state has
        # already been calculated, return it
        if dp[ind1][ind2] != -1:
            return dp[ind1][ind2]

        result = 0

        # If the characters match, consider two options:
        # either leave one character in s1 and s2 or leave
        # one character in s1 and continue matching s2
        if s1[ind1] == s2[ind2]:
            leaveOne = self.countUtil(s1, s2, ind1 - 1, ind2 - 1, dp)
            stay = self.countUtil(s1, s2, ind1 - 1, ind2, dp)

            result = (leaveOne + stay) % self.prime
        else:
            # If characters don't match, just leave
            # one character in s1 and continue matching s2
            result = self.countUtil(s1, s2, ind1 - 1, ind2, dp)

        # Store the result and return it
        dp[ind1][ind2] = result
        return result

    # Function to count the number of
    # distinct subsequences of s in t
    def distinctSubsequences(self, s, t):
        lt = len(s)
        ls = len(t)
        dp = [[-1] * ls for _ in range(lt)]
        return self.countUtil(s, t, lt - 1, ls - 1, dp)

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

    Related: Shortest common supersequence.
    """

    prime = 10**9 + 7

    # Function to count the number of
    # distinct subsequences of s in t
    def distinctSubsequences(self, s, t):
        n = len(s)
        m = len(t)
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize the first row: empty string t can
        # be matched with any non-empty s in one way
        for i in range(n + 1):
            dp[i][0] = 1

        # Initialize the first column:
        # s can't match any non-empty t
        for i in range(1, m + 1):
            dp[0][i] = 0

        # Fill in the DP array
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if s[i - 1] == t[j - 1]:
                    # If the characters match, consider two options:
                    # either leave one character in s and t or leave
                    # one character in s and continue matching t
                    dp[i][j] = (dp[i - 1][j - 1] + dp[i - 1][j]) % self.prime
                else:
                    # If the characters don't match, we can
                    # only leave the current character in s
                    dp[i][j] = dp[i - 1][j]

        # The value at dp[n][m] contains
        # the count of distinct subsequences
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

    Related: Shortest common supersequence.
    """

    prime = 10**9 + 7

    # Function to count the number of
    # distinct subsequences of s in t
    def distinctSubsequences(self, s, t):
        n = len(s)
        m = len(t)
        # Declare an array to store the count of
        # distinct subsequences for each character in s
        prev = [0] * (m + 1)

        # Initialize the count for an empty string (base case)
        prev[0] = 1

        # Iterate through s and t to calculate counts
        for i in range(1, n + 1):

            # Iterate in reverse direction to
            # avoid overwriting values prematurely
            for j in range(m, 0, -1):
                if s[i - 1] == t[j - 1]:
                    # If the characters match, consider two options:
                    # either leave one character in s and t or leave
                    # one character in s and continue matching t
                    prev[j] = (prev[j - 1] + prev[j]) % self.prime
                # No need for an else statement since we
                # can simply leave the previous count as is

        # The value at prev[m] contains
        # the count of distinct subsequences
        return prev[m]

# TC: O(N*M).
# SC: O(M).
