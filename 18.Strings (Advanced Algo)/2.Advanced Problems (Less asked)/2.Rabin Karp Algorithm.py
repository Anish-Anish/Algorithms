"""
Rabin Karp Algorithm

Given a string text and a string pattern, implement the Rabin-Karp algorithm to
find the starting index of all occurrences of pattern in text. If pattern is not
found, return an empty list.

Example 1:
    Input: text = "ababcabcababc", pattern = "abc"
    Output: [2, 5, 10]
        Expalanation : The pattern "abc" is found at indices 2, 5, and 10 in the
        text.

Example 2:
    Input: text = "hello", pattern = "ll"
    Output: [2]
    Explanation: The pattern "ll" is found at index 2 in the text.

Constraints:
    1<= text.length, pattern.length <=5*10^4

Worked example:
    1. Search for "aba" in "ababa". The windows at zero-based indices 0 and 2
       equal "aba".
    2. Report both starts, including the overlap.

Source:
https://takeuforward.org/practice/dsa/rabin-karp-algorithm
"""

# =====================================================
# Brute Force Approach:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForceApproach:
    """
    Steps:
    - Initialize an empty list to store the starting indices where the pattern
      is found in the text.
    - Traverse the text by iterating through each possible starting position
      where the pattern could fit.
    - For each starting position, check if the pattern matches the substring of
      the text starting from that position.

    Related: Z function.
    """

    # Function to find the starting index of all occurrences of pattern in text
    def search(self, pat, txt):
        n = len(pat)
        m = len(txt)

        # List to store the result
        ans = []

        # Traverse the text string
        for i in range(m - n + 1):
            flag = True

            # Check for every character in pattern
            for j in range(n):

                # If characters does not match
                if txt[i + j] != pat[j]:
                    flag = False  # Set the flag as false
                    break

            # if the pattern is found, store the index
            if flag:
                ans.append(i)

        return ans  # Return the stored result

# TC: O(M*N).
# SC: O(K).

# =====================================================
# Optimal Approach:
# Approach: Match candidate windows by direct comparison or rolling hash.
# Pattern: Equal-length windows can be screened with an incrementally updated.


class Solution:
    """
    Steps:
    - Match candidate windows by direct comparison or rolling hash.
    - Equal-length windows can be screened with an incrementally updated hash.

    Related: Z function.
    """

    # Function to find the starting index of all occurrences of pattern in text
    def search(self, pat, txt):
        n = len(pat)
        m = len(txt)

        # Primes for Rabin-Karp algorithm
        p = 7
        mod = 101

        # To store the hash values of pattern and substring of text
        hashPat = 0
        hashText = 0

        pRight = 1
        pLeft = 1

        # Computing the initial hash values
        for i in range(n):
            hashPat = (
                (hashPat + ((ord(pat[i]) - ord('a') + 1) * pRight) % mod) % mod
            )
            hashText = (
                (hashText + ((ord(txt[i]) - ord('a') + 1) * pRight) % mod) % mod
            )
            pRight = (pRight * p) % mod

        # List to store the result
        ans = []

        # Traverse the text string
        for i in range(m - n + 1):

            # If the hash value matches
            if hashPat == hashText:
                # Add the index of the result if the substring matches
                if txt[i:i + n] == pat:
                    ans.append(i)

            # Updating the hash values
            if i < m - n:
                hashText = (
                    (hashText - ((ord(txt[i]) - ord('a') + 1) * pLeft) % mod +
                    mod) % mod
                )
                hashText = (
                    (hashText + ((ord(txt[i + n]) - ord('a') + 1) * pRight) %
                    mod) % mod
                )
                hashPat = (hashPat * p) % mod

                # Updating the prime multiples
                pLeft = (pLeft * p) % mod
                pRight = (pRight * p) % mod

        return ans  # Return the stored result

# TC: O(M).
# SC: O(K).
