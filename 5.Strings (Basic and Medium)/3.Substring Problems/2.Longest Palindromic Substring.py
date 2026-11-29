"""
Longest Palindromic Substring

Given a string s, return the longest palindromic substring in s.

A palindromic substring is a contiguous sequence of characters within the string
that reads the same forward and backward.

Example 1:
    Input: s = "babad"
    Output: "bab"
    Explanation:
        Both "bab" and "aba" are valid palindromic substrings of length 3.
        Return either.

Example 2:
    Input: s = "cbbd"
    Output: "bb"
    Explanation:
        The longest palindrome is "bb" of length 2.

Constraints:
    1 <= s.length <= 1000
    s consists of only English letters (both lowercase and uppercase) and
        digits.

Worked example:
    1. For "cbbd", start at the gap between the two "b" characters.
    2. The "b" pair matches. The next pair is "c" and "d", so stop.
    3. The best substring has length 2 and is "bb".

Source: https://takeuforward.org/practice/dsa/longest-palindromic-substring
"""

# =====================================================
# Solution:
# Approach: Expand around every character and every gap.
# Pattern: A palindrome grows outward from an odd or even center.


class Solution:
    """
    Steps:
    - Try one center on each character and one immediately after it.
    - Expand while both characters exist and match.
    - Keep the largest range and return its substring.

    Related: Count Number of Substrings.
    """

    # Helper function to expand around center
    def expandAroundCenter(self, s, left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return left + 1, right - 1

    # Function to return longest palindromic substring
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        start, end = 0, 0
        for i in range(len(s)):
            # Odd-length palindrome
            l1, r1 = self.expandAroundCenter(s, i, i)
            # Even-length palindrome
            l2, r2 = self.expandAroundCenter(s, i, i + 1)

            # Update longest palindrome
            if r1 - l1 > end - start:
                start, end = l1, r1
            if r2 - l2 > end - start:
                start, end = l2, r2

        return s[start:end+1]

# TC: O(n^2).
# SC: O(1) auxiliary space, excluding the returned substring.
