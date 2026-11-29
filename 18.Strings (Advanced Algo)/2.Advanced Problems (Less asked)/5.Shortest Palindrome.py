"""
Shortest Palindrome

Given a string s convert it into a palindrome by adding characters to the
beginning of it. Return the shortest palindrome you can create by performing
this transformation.

Example 1:
    Input: s = "aacecaaa"
    Output: aaacecaaa
    Explanation: Adding "a" to the front of "aacecaaa" makes it a palindrome:
        "aaacecaaa".

Example 2:
    Input: s = "race"
    Output: ecarace
    Explanation: By adding "eca" in front of "race", the shortest palindrome
        "ecarace" is formed.

Constraints:
    1 <= s.length <= 10^4

Worked example:
    1. The string "abac" begins with palindromic prefix "aba".
    2. Mirror its remaining suffix "c" at the front to get "cabac".

Source:
https://takeuforward.org/practice/dsa/shortest-palindrome
"""

# =====================================================
# Solution:
# Approach: Find the longest palindromic prefix with an LPS table.
# Pattern: Only the remaining suffix needs to be mirrored at the front.


class Solution:
    """
    Steps:
    - Create the reverse of the input string to assist in determining the
      missing characters required for a palindrome.
    - Concatenate the original string, a delimiter ($), and its reverse to form
      a new string.
    - Use the combined string to compute the LPS array. This array determines
      the largest prefix of the original string that matches a suffix of its
      reverse.

    Related: KMP Algorithm or LPS array.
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

    # Function to find the shortest palindrome by inserting
    # characters at the beginning of given string
    def shortestPalindrome(self, s):

        # To store the reverse string
        revs = s[::-1]

        # Forming the combined string
        str_combined = s + '$' + revs

        # Computing the LPS array
        lps = self.computeLPS(str_combined)

        # Calculating the answer
        ans = len(s) - lps[-1]

        # Finding the smallest string to be added in front of the given string
        to_add = revs[:ans]

        # Return the result
        return to_add + s

# TC: O(N).
# SC: O(N).
