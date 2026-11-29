"""
Palindrome partitioning

Given a string s partition string s such that every substring of partition is
palindrome. Return all possible palindrome partition of string s.

Example 1:
    Input: s = "aabaa"
    Output: [
        ["a", "a", "b", "a", "a"],
        ["a", "a", "b", "aa"],
        ["a", "aba", "a"],
        ["aa", "b", "a", "a"],
        ["aa", "b", "aa"],
        ["aabaa"],
    ]
    Explanation:
        Above all are the possible ways in which the string can be partitioned
        so that each substring is a palindrome.

Example 2:
    Input: s = "baa"
    Output: [ [ "b", "a", "a"] , [ "b", "aa" ] ]
    Explanation:
        Above all are the possible ways in which the string can be partitioned
        so that each substring is a palindrome.

Constraints:
    1 <= s.length <= 16
    s contains only lowercase English letters.

Worked example:
    1. For "aab", cutting after one "a" allows ["a", "a", "b"].
    2. Cutting after "aa" allows ["aa", "b"]. The full string is not a
       palindrome.

Source: https://takeuforward.org/practice/dsa/palindrome-partitioning
"""

# =====================================================
# Solution:
# Approach: Backtrack over cuts, testing each candidate for palindrome.
# Pattern: Build partitions from valid prefixes rather than arbitrary cuts.


class Solution:
    """
    Steps:
    - Start from the first unused character.
    - For every endpoint, check whether the candidate substring is a palindrome.
    - Recurse only on valid cuts and save a partition after consuming the
      string.

    Related: Word Search.
    """

    def partition(self, s: str):
        def dfs(index, path):
            # If index reaches the end of the string
            if index == len(s):
                # Add the current partition to the result
                res.append(path[:])
                return
            # Iterate over the substring starting from 'index'
            for i in range(index, len(s)):
                # Check if the substring s[index..i] is a palindrome
                if isPalindrome(index, i):
                    # If true, add it to the current path
                    path.append(s[index:i+1])
                    # Recur for the remaining substring
                    dfs(i+1, path)
                    # Backtrack: remove the last added substring
                    path.pop()

        def isPalindrome(start, end):
            # Check if the substring s[start..end] is a palindrome
            while start <= end:
                # If characters do not match, it's not a palindrome
                if s[start] != s[end]:
                    return False
                start += 1
                end -= 1
            return True # Otherwise, it's a palindrome

        # Resultant list to store all partitions
        res = []
        # Start the depth-first search from index 0
        dfs(0, [])
        return res

# TC: O(n^2 * 2^n) worst case.
# SC: O(n) stack and path, excluding substring and result storage.
