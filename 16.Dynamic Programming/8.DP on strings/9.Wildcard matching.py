"""
Wildcard matching

Given a string str and a pattern pat, implement a pattern matching function that
supports the following special characters:

'?' Matches any single character.

'*' Matches any sequence of characters (including the empty sequence).

The pattern must match the entire string.

Example 1:
    Input: str = "xaylmz", pat = "x?y*z"
    Output: true
    Explanation:
        The pattern "x?y*z" matches the string "xaylmz":
        - '?' matches 'a'
        - '*' matches "lm"
        - 'z' matches 'z'

Example 2:
    Input: str = "xyza", pat = "x*z"
    Output: false
    Explanation:
        The pattern "x*z" does not match the string "xyza" because there is an
        extra 'a' at the end of the string that is not matched by the pattern.

Constraints:
    0 <= length of(str, pattern) <= 200

Worked example:
    1. For text "abc" and pattern "a*c", the literal endpoints match.
    2. Let the star take b. The whole pattern matches.

Source:
https://takeuforward.org/practice/dsa/wildcard-matching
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

    Related: Edit distance.
    """

    # Function to check if a
    # substring of S1 contains only '*'
    def isAllStars(self, S1, i):
        for j in range(i + 1):
            if S1[j] != '*':
                return False
        return True

    # Function to check if S1 matches
    # S2 using wildcard pattern matching
    def wildcardMatchingUtil(self, S1, S2, i, j):
        # Base Cases
        if i < 0 and j < 0:
            return True
        if i < 0 and j >= 0:
            return False
        if j < 0 and i >= 0:
            return self.isAllStars(S1, i)

        # If the characters at the current
        # positions match or S1 has a '?'
        if S1[i] == S2[j] or S1[i] == '?':
            return self.wildcardMatchingUtil(S1, S2, i - 1, j - 1)

        # Two options: either '*' represents an
        # empty string or it matches a character in S2
        if S1[i] == '*':
            return (self.wildcardMatchingUtil(S1, S2, i - 1, j) or
                    self.wildcardMatchingUtil(S1, S2, i, j - 1))
        return False

    # Function to check if 'Str' matches
    # 'pat' using wildcard pattern matching
    def wildCard(self, str, pat):
        n = len(str)
        m = len(pat)
        return self.wildcardMatchingUtil(pat, str, m - 1, n - 1)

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

    Related: Edit distance.
    """

    # Function to check if a
    # substring of S1 contains only '*'
    def isAllStars(self, S1, i):
        for j in range(i + 1):
            if S1[j] != '*':
                return False
        return True

    # Function to check if S1 matches S2
    # using wildcard pattern matching
    def wildcardMatchingUtil(self, S1, S2, i, j, dp):
        # Base Cases
        if i < 0 and j < 0:
            return True
        if i < 0 and j >= 0:
            return False
        if j < 0 and i >= 0:
            return self.isAllStars(S1, i)

        # If the result for this state has
        # already been calculated, return it
        if dp[i][j] != -1:
            return dp[i][j] == 1

        # If the characters at the current
        # positions match or S1 has a '?'
        if S1[i] == S2[j] or S1[i] == '?':
            dp[i][j] = (
                1 if self.wildcardMatchingUtil(S1, S2, i - 1, j - 1, dp) else 0
            )
            return dp[i][j] == 1
        if S1[i] == '*':
            # Two options: either '*' represents an
            # empty string or it matches a character in S2
            match = (
                self.wildcardMatchingUtil(S1, S2, i - 1, j, dp) or
                self.wildcardMatchingUtil(S1, S2, i, j - 1, dp)
            )
            dp[i][j] = 1 if match else 0
            return match
        else:
            dp[i][j] = 0
            return False

    # Function to check if 'str' matches
    # 'pat' using wildcard pattern matching
    def wildCard(self, string, pattern):
        n = len(string)
        m = len(pattern)

        # Create a DP table for
        # memoization, initialized with -1
        dp = [[-1 for _ in range(n)] for _ in range(m)]

        return self.wildcardMatchingUtil(pattern, string, m - 1, n - 1, dp)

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

    Related: Edit distance.
    """

    # Function to check if 'str' matches
    # 'pat' using wildcard pattern matching
    def wildCard(self, string, pattern):
        n = len(string)
        m = len(pattern)

        # Create a DP table for
        # tabulation, initialized with False
        dp = [[False for _ in range(m + 1)] for _ in range(n + 1)]

        # Base Case: empty pattern matches empty string
        dp[0][0] = True

        # Base Case: pattern vs empty string
        for i in range(1, m + 1):
            dp[0][i] = (pattern[i - 1] == '*') and dp[0][i - 1]

        # Fill the table
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                # If the characters at the current
                # positions match or pat has a '?'
                if pattern[j - 1] == string[i - 1] or pattern[j - 1] == '?':
                    dp[i][j] = dp[i - 1][j - 1]
                elif pattern[j - 1] == '*':
                    # Two options: either '*' represents an
                    # empty string or it matches a character in str
                    dp[i][j] = dp[i - 1][j] or dp[i][j - 1]
                else:
                    dp[i][j] = False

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

    Related: Edit distance.
    """

    # Function to check if 'str' matches
    # 'pat' using wildcard pattern matching
    def wildCard(self, string, pattern):
        n = len(string)
        m = len(pattern)

        # Create two DP rows for
        # tabulation, initialized with False
        prev = [False] * (n + 1)
        curr = [False] * (n + 1)

        # Base Case: empty pattern matches empty string
        prev[0] = True

        # Base Case: pattern vs empty string
        for i in range(1, m + 1):
            curr[0] = (pattern[i - 1] == '*') and prev[0]

            for j in range(1, n + 1):
                # If the characters at the current
                # positions match or pat has a '?'
                if pattern[i - 1] == string[j - 1] or pattern[i - 1] == '?':
                    curr[j] = prev[j - 1]
                elif pattern[i - 1] == '*':
                    # Two options: either '*' represents an
                    # empty string or it matches a character in str
                    curr[j] = prev[j] or curr[j - 1]
                else:
                    curr[j] = False

            # Move current row to previous for next iteration
            prev = curr[:]

        return prev[n]

# TC: O(N*M).
# SC: O(M).
