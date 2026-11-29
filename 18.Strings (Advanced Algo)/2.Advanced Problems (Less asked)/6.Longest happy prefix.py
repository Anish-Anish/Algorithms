"""
Longest happy prefix

Given a string s, return the longest happy prefix of s. A happy prefix is a
string that is both a proper prefix and a proper suffix.

If no such prefix exists, return an empty string "".

Example 1:
    Input: s = "ababab"
    Output: "abab"
    Explanation: "abab" is the longest prefix which is also suffix. They can
        overlap in the original string.

Example 2:
    Input: s = "aaaa"
    Output: "aaa"
    Explanation: "aaa" is the longest prefix which is also a suffix in the
        string "aaaa".

Constraints:
    1 <= s.length <= 10^4

Worked example:
    1. In "ababab", the first four and last four characters are both "abab".
    2. No longer proper prefix matches the suffix, so return "abab".

Source:
https://takeuforward.org/practice/dsa/longest-happy-prefix
"""

# =====================================================
# Solution:
# Approach: Use the final LPS entry for the longest proper matching border.
# Pattern: A happy prefix is a proper prefix that is also a suffix.


class Solution:
    """
    Steps:
    - Compute the Longest Prefix Suffix (LPS) array using the KMP preprocessing
      technique.
    - The LPS array stores the length of the longest proper prefix which is also
      a suffix for each prefix of the string.
    - The final value in the LPS array indicates the length of the longest happy
      prefix.

    Related: Shortest Palindrome.
    """

    # Compute the Longest prefix suffix array for the combined string
    def computeLPS(self, s):
        n = len(s)  # size of string

        # To store the longest prefix suffix
        LPS = [0] * n

        i, j = 1, 0

        # Iterate on the string
        while i < n:
            # If the character matches
            if s[i] == s[j]:
                LPS[i] = j + 1
                i += 1
                j += 1

            # Otherwise
            else:
                # Trace back j pointer till it does not match
                while j > 0 and s[i] != s[j]:
                    j = LPS[j - 1]

                # If a match is found
                if s[i] == s[j]:
                    LPS[i] = j + 1
                    j += 1
                i += 1

        return LPS  # Return the computed LPS array

    # Function to find the longest happy
    # prefix of the given string
    def lps(self, s):
        LPS = self.computeLPS(s)
        return s[:LPS[-1]]

# TC: O(N).
# SC: O(N).
