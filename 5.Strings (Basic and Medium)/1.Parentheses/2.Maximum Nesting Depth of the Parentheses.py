"""
Maximum Nesting Depth of the Parentheses

A string s is a valid parentheses string (VPS) if it meets the following
conditions:

It only contains digits 0-9, arithmetic operators +, -, *, /, and parentheses (,
).
The parentheses are balanced and correctly nested.

Your task is to compute the maximum nesting depth of parentheses in s. The
nesting depth is the highest number of parentheses that are open at the same
time at any point in the string.

Example 1:
    Input: s = "(1+(2*3)+((8)/4))+1"
    Output: 3
    Explanation:
        The deepest nested sub-expression is ((8)/4), which has 3 layers of
        parentheses.

Example 2:
    Input: s = "(1)+((2))+(((3)))"
    Output: 3
    Explanation:
        The digit '3' is enclosed in 3 pairs of parentheses.

Constraints:
    1 <= s.length <= 100
    s consists of digits 0-9, arithmetic operators (+, -, *, /), and parentheses
        ( and ).
    It is guaranteed that s is a valid parentheses string (VPS).

Worked example:
    1. In "(1)+((2))+(((3)))", ignore digits and operators.
    2. The three groups reach depths 1, 2, and 3. Each group returns to zero.
    3. Return the highest depth, 3.

Source:
https://takeuforward.org/practice/dsa/maximum-nesting-depth-of-the-parentheses
"""

# =====================================================
# Brute:
# Approach: Stack of currently open parentheses.
# Pattern: When nesting calls for tracking open items, stack size gives depth.


class SolutionBrute:
    """
    Steps:
    - Push each opening parenthesis and update the largest stack size.
    - Pop when a closing parenthesis appears and ignore other characters.

    Related: Remove Outermost Parentheses.
    """

    def maxDepth(self, s: str) -> int:
        # Stack to track '('
        stack = []
        # Variable to track max depth
        max_depth = 0

        # Iterate through characters
        for c in s:
            if c == '(':
                stack.append(c)
                max_depth = max(max_depth, len(stack))
            elif c == ')':
                if stack:
                    stack.pop()

        # Return max depth
        return max_depth

# TC: O(n).
# SC: O(d), where d is the maximum depth.

# =====================================================
# Optimal:
# Approach: One counter for the current depth and one for the maximum.
# Pattern: For balanced parentheses, you only need the count of open pairs.


class Solution:
    """
    Steps:
    - Increase depth at an opening parenthesis and record the new maximum.
    - Decrease depth at a closing parenthesis. Skip other characters.

    Related: Remove Outermost Parentheses.
    """

    def maxDepth(self, s: str) -> int:
        depth = 0
        max_depth = 0
        # Traverse the string
        for c in s:
            # Track current and maximum depth
            if c == '(':
                depth += 1
                max_depth = max(max_depth, depth)
            elif c == ')':
                depth -= 1
        return max_depth

# TC: O(n).
# SC: O(1).
