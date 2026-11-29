"""
Remove Outermost Parentheses

A valid parentheses string is defined by the following rules:

It is the empty string "".
If A is a valid parentheses string, then so is "(" + A + ")".
If A and B are valid parentheses strings, then A + B is also valid.

A primitive valid parentheses string is a non-empty valid string that cannot be
split into two or more non-empty valid parentheses strings.

Given a valid parentheses string s, consider its primitive decomposition: s = P1
+ P2 + ... + Pk, where Pi are primitive valid parentheses strings.

Return s after removing the outermost parentheses of every primitive string in
the primitive decomposition of s.

Example 1:
    Input: s = "((()))"
    Output: "(())"
    Explanation:
        The input string is a single primitive: "((()))".
        Removing the outermost layer yields: "(())".

Example 2:
    Input: s = "()(()())(())"
    Output: "()()()"
    Explanation:
        Primitive decomposition: "()" + "(()())" + "(())"
        After removing outermost parentheses: "" + "()()" + "()"
        Final result: "()()()".

Constraints:
    1 <= s.length <= 10^5
    s[i] is either '(' or ')'
    s is a valid parentheses string

Worked example:
    1. Take s = "()(()())(())". The depth returns to zero after each primitive.
    2. The first primitive "()" leaves "". The second "(()())" leaves "()()".
    3. The last "(())" leaves "()". Join the pieces to get "()()()".

Source: https://takeuforward.org/practice/dsa/remove-outermost-parentheses
"""

# =====================================================
# Solution:
# Approach: Depth counter + output buffer.
# Pattern: Depth transitions 0 to 1 and 1 to 0 mark the outer parentheses.


class Solution:
    """
    Steps:
    - Before incrementing for an opening parenthesis, append it only if depth is
      positive.
    - After decrementing for a closing parenthesis, append it only if depth is
      positive.
    - Join the kept characters in order.

    Related: Maximum Nesting Depth of the Parentheses.
    """

    # Function to remove outermost parentheses from every
    # primitive in a valid parentheses string
    def removeOuterParentheses(self, s: str) -> str:
        # Initialize result string
        res = []

        # Initialize balance counter
        balance = 0

        # Traverse input string
        for c in s:
            # If opening bracket
            if c == '(':
                # Append if not outermost
                if balance > 0:
                    res.append(c)
                # Increment balance
                balance += 1
            else: # closing bracket
                # Decrement balance
                balance -= 1
                # Append if not outermost
                if balance > 0:
                    res.append(c)

        # Return result string
        return ''.join(res)

# TC: O(n).
# SC: O(n) for building the output; O(1) for the depth counter.
