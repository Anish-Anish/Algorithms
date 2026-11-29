"""
Count Palindromic Subsequences

You are given a string s consisting of lowercase English letters.

Return the total number of palindromic subsequences present in the string.

A subsequence is a sequence that can be derived from another string by deleting
some or no characters without changing the order of the remaining characters.

A palindromic subsequence is one that reads the same forward and backward.

Example 1:
    Input: s = "abcd"
    Output: 4
    Explanation: Only the single characters are palindromic: "a", "b", "c", "d"

Example 2:
    Input: s = "aab"
    Output: 4
    Explanation: The palindromic subsequences are: "a", "a", "b", and "aa"

Constraints:
    1 <= s.length <= 30
    All characters in s are lowercase English letters.
    The answer can be large, but you do not need to take modulo.
    Subsequences need not be distinct — count all valid palindromic
        subsequences.

Worked example:
    1. In "abc", each individual letter is a palindrome.
    2. There is no matching pair of endpoints, so only the three singletons
       count.

Source:
https://takeuforward.org/practice/dsa/count-palindromic-subsequences
"""

s = "aaa"

# =====================================================
# Brute Force:
# Approach: Count palindromic subsequences within each substring interval.
# Pattern: Endpoint matches and overlaps determine what the subinterval counts.


class SolutionBruteForce:
    """
    Steps:
    - Define a recursive function solve(i, j) that returns the number of
      palindromic subsequences in the substring s[i...j].
    - If i > j, return 0 because it's an invalid range. If i == j, return 1
      because a single character is always a palindrome.
    - Use a 2D memo table dp[i][j] to store precomputed results and avoid
      redundant calculations.

    Related: Word Break.
    """

    # Function to count palindromic subsequences using memoization
    def countPalSubseq(self, s: str) -> int:
        # Get the length of the string
        n = len(s)
        # Initialize DP table with -1
        dp = [[-1]*n for _ in range(n)]

        # Recursive helper function
        def helper(i, j):
            # Base case: single character
            if i == j:
                return 1
            # Base case: invalid substring
            if i > j:
                return 0
            # Return cached result if already computed
            if dp[i][j] != -1:
                return dp[i][j]

            # If characters match, sum cases
            if s[i] == s[j]:
                dp[i][j] = 1 + helper(i+1, j) + helper(i, j-1)
            else:
                # If characters differ, subtract overlapping case
                dp[i][j] = helper(i+1, j) + helper(i, j-1) - helper(i+1, j-1)
            # Return computed value
            return dp[i][j]

        # Start recursion for entire string
        return helper(0, n-1)

# TC: O(n²).
# SC: O(n²).

# =====================================================
# Optimal:
# Approach: Count palindromic subsequences within each substring interval.
# Pattern: Endpoint matches and overlaps determine what the subinterval counts.


class Solution:
    """
    Steps:
    - Initialize a 2D DP table dp[n][n] where n is the length of the string.
    - Set dp[i][i] = 1 for all i, since single characters are palindromes.
    - Iterate over substring lengths from 2 to n.

    Related: Word Break.
    """

    # Function to count palindromic subsequences in string s
    def countPalSubseq(self, s: str) -> int:
        n = len(s)

        # Create a DP table where dp[i][j] stores the count of
        # palindromic subsequences in substring s[i..j]
        dp = [[0] * n for _ in range(n)]

        # Fill the DP table for substrings of length 1
        # Every single character is a palindrome of length 1
        for i in range(n):
            dp[i][i] = 1

        # Consider all substring lengths starting from 2 to n
        for length in range(2, n + 1):
            # Iterate over all possible starting indices i
            for i in range(n - length + 1):
                j = i + length - 1

                # If characters at start and end match
                if s[i] == s[j]:
                    # Count palindromes by including both characters,
                    # plus palindromes in s[i+1..j] and s[i..j-1]
                    dp[i][j] = 1 + dp[i + 1][j] + dp[i][j - 1]
                else:
                    # If characters differ, subtract overlapping palindromes
                    # counted twice in dp[i+1][j] and dp[i][j-1]
                    dp[i][j] = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1]

        # The answer for the whole string is stored in dp[0][n-1]
        return dp[0][n - 1]

# TC: O(n²).
# SC: O(n²).
