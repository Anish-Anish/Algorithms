"""
Z function

Given two strings, one is a text string, text, and the other is a pattern
string, pattern. Print the indexes of all occurrences of the pattern string in
the text string using the Z function algorithm. Use 0-based indexing while
returning the indices.

Example 1:
    Input: text = "xyzabxyzabxyz", pattern = "xyz"
    Output: 0 5 10
        Expalanation : The pattern "xyz" occurs three times in text, starting at
        indices 0, 5, and 10.

Example 2:
    Input: text = "cabcdab", pattern = "abc"
    Output: 1
        Expalanation : The pattern "abc" occurs one time in text, starting at
        index 1.

Constraints:
    1<= text.length, pattern.length <=5*10^4

Worked example:
    1. Join "aba", a separator, and "ababa".
    2. The text positions 0 and 2 have a prefix match of length 3, so both are
       matches.

Source:
https://takeuforward.org/practice/dsa/z-function
"""

# =====================================================
# Brute Force Approach:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForceApproach:
    """
    Steps:
    - Combine Pattern and Text using a delimiter forming a combined string.
      Compute the Z-array for the combined string.
    - The indices of all matches are returned as the final output.

    Related: Rabin Karp Algorithm.
    """

    # Compute the Z array for the combined string
    def computeZarray(self, s):
        n = len(s)  # size of string

        Z = [0] * n  # Z-array

        # For every character
        for i in range(1, n):
            # Increment Z[i] till the characters matches with the prefix
            while i + Z[i] < n and s[i + Z[i]] == s[Z[i]]:
                Z[i] += 1

        return Z  # Return the computed Z-array

    # Function to find all indices of pattern in text
    def search(self, text, pattern):
        s = pattern + '$' + text  # Combined string

        # Function call to find the Z array for the combined string
        Z = self.computeZarray(s)

        # Length of pattern and text
        n = len(text)
        m = len(pattern)

        # To store the result
        ans = []

        # Iterate on the combined string after the delimiter
        for i in range(m+1, len(s)):
            if Z[i] == m:
                ans.append(i - (m + 1))

        return ans

# TC: O(N^2).
# SC: O(N).

# =====================================================
# Optimal Approach:
# Approach: Compute prefix-match lengths in the pattern-plus-text string.
# Pattern: A Z value equal to the pattern length marks a full occurrence.


class Solution:
    """
    Steps:
    - Compute prefix-match lengths in the pattern-plus-text string.
    - A Z value equal to the pattern length marks a full occurrence.

    Related: Rabin Karp Algorithm.
    """

    # Compute the Z array for the combined string
    def computeZarray(self, s):
        n = len(s)  # size of string

        Z = [0] * n  # Z-array

        # Pointers to mark the window
        left, right = 0, 0

        # For every character
        for i in range(1, n):

            # Out of window
            if i > right:
                while i + Z[i] < n and s[i + Z[i]] == s[Z[i]]:
                    Z[i] += 1

            # Else (Inside the window)
            else:
                # Check for inside
                if i + Z[i - left] <= right:
                    Z[i] = Z[i - left]

                # Else compute again using brute force method
                else:
                    Z[i] = right - i + 1  # Take the answer till boundary

                    # Start matching beyond boundary using brute force
                    while i + Z[i] < n and s[i + Z[i]] == s[Z[i]]:
                        Z[i] += 1

            # Update the window only if it extends beyond current boundary
            if i + Z[i] - 1 > right:
                left = i
                right = i + Z[i] - 1

        return Z  # Return the computed Z-array

    # Function to find all indices of pattern in text
    def search(self, text, pattern):
        s = pattern + '$' + text  # Combined string

        # Function call to find the Z array for the combined string
        Z = self.computeZarray(s)

        # Length of pattern and text
        n, m = len(text), len(pattern)

        # To store the result
        ans = []

        # Iterate on the combined string after the delimiter
        for i in range(m+1, len(s)):
            if Z[i] == m:
                ans.append(i - (m + 1))

        return ans

# TC: O(N).
# SC: O(N).
