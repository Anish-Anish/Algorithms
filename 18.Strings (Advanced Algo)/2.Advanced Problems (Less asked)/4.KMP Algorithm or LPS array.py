"""
KMP Algorithm or LPS array

Given two strings, one is a text string, text, and the other is a pattern
string, pattern. Find and print the indices of all the occurrences of the
pattern string within the text string. Use 0-based indexing for the indices, and
ensure that the indices are in ascending order. If the pattern does not occur in
the text, return an empty list.

Implement this solution using the Knuth-Morris-Pratt (KMP) algorithm for
efficient pattern matching.

Example 1:
    Input: text = "abracadabra", pattern = "abra"
    Output: 0 7
        Expalanation : The pattern "abra" appears at the 0st and 7th positions
        in the text "abracadabra".

Example 2:
    Input: text = "abcabcabc", pattern = "abc"
    Output: 0 3 6
        Expalanation : The pattern "abc" appears at the 0st, 3th, and 6th
        positions in the text "abcabcabc".

Constraints:
    1<= text.length, pattern.length <=5*10^4

Worked example:
    1. Search for "aba" in "ababa". The first match starts at 0.
    2. Keep the matching suffix a for the next comparison. A second match starts
       at 2.

Source:
https://takeuforward.org/practice/dsa/kmp-algorithm-or-lps-array
"""

# =====================================================
# Brute Force Approach:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForceApproach:
    """
    Steps:
    - Combine Pattern and Text using a delimiter forming a combined string.
      Compute the LPS array for the combined string.
    - Initialize the LPS array with all values set to 0.
    - For each position in the string, check all possible prefix lengths that
      could also be suffixes.

    Related: Z function.
    """

    # Compute the Longest prefix suffix array for the combined string
    def computeLPS(self, s):
        n = len(s)  # size of string

        # To store the longest prefix suffix
        LPS = [0] * n

        # Iterate on the string
        for i in range(1, n):

            # For all possible lengths
            for length in range(1, i + 1):
                if s[:length] == s[i - length + 1: i + 1]:
                    LPS[i] = length

        return LPS  # Return the computed LPS array

    # Function to find all indices of pattern in text
    def search(self, pattern, text):
        s = pattern + '$' + text  # Combined string

        # Function call to find the LPS array for the combined string
        LPS = self.computeLPS(s)

        # Length of pattern and text
        n, m = len(text), len(pattern)

        # To store the result
        ans = []

        # Iterate on the combined string after the delimiter
        for i in range(m + 1, len(s)):
            if LPS[i] == m:
                ans.append(i - 2 * m)

        return ans

# TC: O(N3).
# SC: O(N).

# =====================================================
# Optimal Approach:
# Approach: Use a longest-prefix-suffix table to reuse matched characters.
# Pattern: A prefix that is also a suffix can be reused after a mismatch.


class Solution:
    """
    Steps:
    - Combine Pattern and Text using a delimiter forming a combined string.
      Compute the LPS array for the combined string. To compute the LPS array.
    - Initialize the LPS array with the first value as 0 and a pointer (j) to
      track the length of the longest prefix suffix.
    - Traverse the string and compare the current character with the character
      at the tracked position.

    Related: Z function.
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

    # Function to find all indices of pattern in text
    def search(self, pattern, text):
        s = pattern + '$' + text  # Combined string

        # Function call to find the LPS array for the combined string
        LPS = self.computeLPS(s)

        # Length of pattern and text
        n, m = len(text), len(pattern)

        # To store the result
        ans = []

        # Iterate on the combined string after the delimiter
        for i in range(m + 1, len(s)):
            if LPS[i] == m:
                ans.append(i - 2 * m)

        return ans

# TC: O(N).
# SC: O(N).
