"""
Generate Parentheses

Given an integer n. Generate all possible combinations of well-formed
parentheses of length 2 x N.

Example 1:
    Input: n = 3
    Output: [ "((()))" , "(()())" , "(())()" , "()(())" , "()()()" ]

Example 2:
    Input: 2
    Output: [ "(())" , "()()" ]

Constraints:
    1 <= n <= 8

Worked example:
    1. For n = 2, start with one open parenthesis. You can open again or close
       it.
    2. Opening again leads to "(())". Closing and opening the next pair gives
       "()()".

Source: https://takeuforward.org/practice/dsa/generate-parentheses
"""

# =====================================================
# Solution:
# Approach: Backtrack with opening and closing counts.
# Pattern: A valid prefix never closes more pairs than it has opened.


class Solution:
    """
    Steps:
    - Add an opening parenthesis while one remains available.
    - Add a closing parenthesis only when an open one is unmatched.
    - Save strings with n of each type.

    Related: Generate Binary Strings Without Consecutive 1s.
    """

    def generateParenthesis(self, n: int):
        # Generates all combinations of n pairs of balanced parentheses.
        # :param n: The number of pairs of parentheses.
        # :return: A list containing all valid combinations of parentheses.
        # List to store the result
        ans = []
        # Start the recursive generation with initial values
        self.backtrack(0, 0, n, "", ans)
        return ans

    def backtrack(
        self, open_count: int, close_count: int, n: int,
        current: str, ans: list
    ):
        # A recursive helper function to generate all combinations
        # of balanced parentheses.
        # :param open_count: The number of open parentheses used so far.
        # :param close_count: The number of close parentheses used so far.
        # :param n: The total number of pairs of parentheses.
        # :param current: The current string being built.
        # :param ans: The list storing all valid combinations.
        # Base case: if the number of open and close parentheses used
        # is equal to the total number of pairs, add the string to the result.
        if open_count == close_count == n:
            ans.append(current)
            return

        # If the number of open parentheses used is less than the total
        # number of pairs, add an open parenthesis and call the function
        # recursively.
        if open_count < n:
            self.backtrack(open_count + 1, close_count, n, current + '(', ans)

        # If the number of close parentheses used is less than the number
        # of open parentheses, add a close parenthesis and call the function
        # recursively.
        if close_count < open_count:
            self.backtrack(open_count, close_count + 1, n, current + ')', ans)

# TC: O(n * Catalan(n)) output work.
# SC: O(n) recursion depth, plus strings and output.
