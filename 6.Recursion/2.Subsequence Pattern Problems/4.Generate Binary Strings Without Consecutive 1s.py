"""
Generate Binary Strings Without Consecutive 1s

Given an integer n, return all binary strings of length n that do not contain
consecutive 1s. Return the result in lexicographically increasing order.

A binary string is a string consisting only of characters '0' and '1'.

Example 1:
    Input: n = 3
    Output: ["000", "001", "010", "100", "101"]
    Explanation:
        All strings are of length 3 and do not contain consecutive 1s.

Example 2:
    Input: n = 2
    Output: ["00", "01", "10"]

Constraints:
    1 <= n <= 20

Worked example:
    1. For n = 3, a prefix ending in 1 must append 0 before another 1 can be
       tried.
    2. The valid strings are "000", "001", "010", "100", and "101".

Source: TUF A2Z DSA Sheet / Recursion / Subsequence Pattern Problems
"""

# =====================================================
# Solution:
# Approach: Backtracking that remembers the previous bit.
# Pattern: Only the previous bit determines whether another 1 is legal.


class Solution:
    """
    Steps:
    - Always try appending 0.
    - Try appending 1 only when the previous bit is not 1.
    - Save the string when it reaches length n.

    Related: Generate Parentheses.
    """

    # Helper function
    def backtrack(self, s, n, prev, result):
        # If string reaches length n, add to result
        if len(s) == n:
            result.append(s)
            return
        # Add '0' and recurse
        self.backtrack(s + "0", n, '0', result)
        # Add '1' only if previous char is not '1'
        if prev != '1':
            self.backtrack(s + "1", n, '1', result)

    # Main function
    def generateBinaryStrings(self, n):
        result = []
        self.backtrack("", n, '0', result)
        return result

# TC: O(n * F(n + 2)) output work.
# SC: O(n) recursion depth, plus strings and output.
