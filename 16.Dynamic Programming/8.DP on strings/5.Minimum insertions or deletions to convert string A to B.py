"""
Minimum insertions or deletions to convert string A to B

Given two strings str1 and str2, find the minimum number of insertions and
deletions in string str1 required to transform str1 into str2.

Insertion and deletion of characters can take place at any position in the
string.

Example 1:
    Input: str1 = "kitten", str2 = "sitting"
    Output: 5
    Explanation: To transform "kitten" to "sitting", delete "k" to get "itten",
        insert "s" at the beginning to get "sitten", delete "e" to get "sittn",
        then insert "i" to get "sittin", and insert "g" at the end to get
        "sitting".To transform "kitten" to "sitting", delete "k" and insert "s"
        to get "sitten", then insert "i" to get "sittin", and insert "g" at the
        end to get "sitting".

Example 2:
    Input: str1 = "flaw", str2 = "lawn"
    Output: 2
    Explanation: To transform "flaw" to "lawn", delete "f" and insert "n" at the
        end. Hence minimum number of operations required is 2".

Constraints:
    1 <= str1.length, str2.length <= 1000

Worked example:
    1. For "abc" and "adc", retain "ac".
    2. Delete b and insert d, for two operations.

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

    Related: Minimum insertions to make string palindrome.
    """

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, s1, s2):
        n = len(s1)
        m = len(s2)

        # Initialize the DP table
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Fill in the DP table to calculate length of LCS
        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):

                # Characters match, increment LCS length
                if s1[ind1 - 1] == s2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]

                else:
                    dp[ind1][ind2] = max(dp[ind1 - 1][ind2], dp[ind1][ind2 - 1])

        # Return the length of Longest Common Subsequence
        return dp[n][m]

    # Function to calculate the minimum insertions
    # required to make a string palindrome
    def minOperations(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Calculate the length of the longest
        # common subsequence between str1 and str2
        k = self.lcs(str1, str2)

        # Calculate the minimum operations
        # required to convert str1 to str2
        return (n - k) + (m - k)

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

    Related: Minimum insertions to make string palindrome.
    """

    # Function to calculate the length
    # of the Longest Common Subsequence
    def lcs(self, s1, s2):
        n = len(s1)
        m = len(s2)

        # Declare two arrays to store the previous
        # and current rows of DP values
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
            prev = cur.copy()

        # The value at prev[m] contains length of LCS
        return prev[m]

    # Function to calculate the minimum insertions
    # required to make a string palindrome
    def minOperations(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Calculate the length of the longest
        # common subsequence between str1 and str2
        k = self.lcs(str1, str2)

        # Calculate the minimum operations
        # required to convert str1 to str2
        return (n - k) + (m - k)

# TC: O(N*M).
# SC: O(M).
