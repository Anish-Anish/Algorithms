"""
Number of distinct substrings in a string

Given a string s, determine the number of distinct substrings (including the
empty substring) of the given string.

A string B is a substring of a string A if B can be obtained by deleting several
characters (possibly none) from the start of A and several characters (possibly
none) from the end of A.

Two strings X and Y are considered different if there is at least one index i
such that the character of X at index i is different from the character of Y at
index i (X[i] != Y[i]).

Example 1:
    Input: s = "aba"
    Output: 6
    Explanation:
        The distinct substrings are "a", "ab", "ba", "b", "aba", "".

Example 2:
    Input: s = "abc"
    Output: 7
    Explanation:
        The distinct substrings are "a", "ab", "abc", "b", "bc", "c", "".

Constraints:
    1 <= s.length <= 10^3
    s consist of only lowercase English letters.

Worked example:
    1. In "aba", the nonempty substrings are a, b, ab, ba, and aba.
    2. Including the empty substring gives 6.

Source:
https://takeuforward.org/practice/dsa/number-of-distinct-substrings-in-a-string
"""

# =====================================================
# Brute Force Approach:
# Approach: Track candidates in a set or frequency table.
# Pattern: Use stored candidates for membership checks.


class SolutionBruteForceApproach:
    """
    Steps:
    - Initialize an empty set to store distinct substrings.
    - Use an outer loop to iterate through each character of the string. This
      character will serve as the starting point for substrings.
    - For each starting character, use a nested loop to construct all possible
      substrings beginning from that character.

    Related: Longest Word with All Prefixes.
    """

    def countDistinctSubstring(self, s: str) -> int:
        substrings = set()

        # Iterate through each character of the string
        for i in range(len(s)):
            substring = ""
            # Construct all possible substrings
            # starting from the current character
            for j in range(i, len(s)):
                substring += s[j]
                substrings.add(substring)

        # Include empty substring
        substrings.add("")

        # Return number of distinct substrings
        return len(substrings)

# TC: O(N2 X log M).
# SC: O(N3).

# =====================================================
# Optimal Approach:
# Approach: Enumerate substrings and deduplicate them with a set.
# Pattern: The same substring can occur at more than one start.


class Solution:
    """
    Steps:
    - Initialize an empty set to store distinct substrings.
    - Use an outer loop to iterate through each character of the string. This
      character will serve as the starting point for substrings.
    - For each starting character, use a nested loop to construct all possible
      substrings beginning from that character.

    Related: Longest Word with All Prefixes.
    """

    def countDistinctSubstring(self, s: str) -> int:
        substrings = set()

        # Iterate through each character of the string
        for i in range(len(s)):
            substring = ""
            # Construct all possible substrings
            # starting from the current character
            for j in range(i, len(s)):
                substring += s[j]
                substrings.add(substring)

        # Include empty substring
        substrings.add("")

        # Return number of distinct substrings
        return len(substrings)

# TC: O(N2 X log M).
# SC: O(N3).
