"""
Minimum number of bracket reversals to make an expression balanced

Given a string s consisting of only opening and closing brackets '(' and ')',
find out the minimum number of reversals required to convert the string into a
balanced expression.

If it is not possible to make the brackets balanced, return -1. A reversal means
changing '(' to ')' or vice-versa.

A balanced expression is a string where:

It is empty, or

Every opening bracket '(' has exactly one corresponding closing bracket ')'

Every closing bracket ')' has exactly one corresponding opening bracket '('

Brackets are properly nested, meaning every opened bracket is closed before any
outer bracket is closed

Example 1:
    Input: s = ")(())((("
    Output: 3
    Explanation: One way to balance is:
        "((())())". There is no balanced sequence
        that can be formed in lesser reversals.

Example 2:
    Input: s = "(()((()(())(("
    Output: -1
    Explanation: There's no way we can balance
        this sequence of braces.

Constraints:
    1 <= s.length <= 10^4

Worked example:
    1. In ")(", no pair can cancel.
    2. Reverse both characters to obtain "()". The minimum is 2.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Strings (Advanced Algo) / Medium Problems
"""

# =====================================================
# Solution:
# Approach: Cancel matched pairs and count the remaining reversals.
# Pattern: Only unmatched opens and closes affect the minimum number of flips.


class Solution:
    """
    Steps:
    - If the length of the string is odd, it's impossible to balance the
      parentheses, so return -1.
    - Initialize counters to track unbalanced opening and closing brackets.
    - Increase the count for opening brackets.

    Related: Reverse every word in a string.
    """

    # Function to find the minimum number of reversals required
    # to convert the string into a balanced expression.
    def countRev(self, s: str) -> int:
        n = len(s) # Size of string

        # If string is of odd length, it is not
        # possible to balance the paranthesis
        if n % 2 != 0:
            return -1

        # To store the count of opening and closing brackets
        open = 0
        close = 0

        for i in range(n):
            # Increment open count if opening bracket is found
            if s[i] == '(':
                open += 1

            # Else (closing bracket is found)
            else:
                # If a opening bracket is there, a pair
                # of balanced paranthesis is formed
                if open > 0:
                    open -= 1

                # Otherwise the closing bracket remain unbalanced
                else:
                    close += 1

        # Computing the result
        ans = (open // 2) + (open % 2) + (close // 2) + (close % 2)

        return ans # Return the result

# TC: O(n).
# SC: O(1).
