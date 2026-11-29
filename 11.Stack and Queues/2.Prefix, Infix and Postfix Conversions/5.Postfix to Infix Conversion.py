"""
Postfix to Infix Conversion

You are given a valid postfix expression as a string, where:

Operands are single lowercase English letters ('a' to 'z')

Operators are binary: '+', '-', '*', '/'

The expression contains no spaces and is guaranteed to be syntactically valid.

Write a function to convert the given postfix expression into a valid infix
expression.

Use parentheses to clearly represent the evaluation order of the expression.

Example 1:
    Input: "ab+"
    Output: "(a+b)"
    Explanation:
        postfix : a b +
        infix : (a + b)

Example 2:
    Input: "abc*+"
    Output: "(a+(b*c))"

Constraints:
    1 <= postExp.length <= 16000
    postExp consists only of lowercase letters (a‒z) as operands and the four
        binary operators + - * /.
    The given postfix expression is guaranteed valid (every operator has exactly
        two operands).

Worked example:
    1. For "ab*c-", push a and b, then combine them at '*' to get "(a*b)".
    2. Push c, then read '-'. Pop c as the right operand and "(a*b)" as the
       left.
    3. The fully parenthesized result is "((a*b)-c)".

Source:
https://takeuforward.org/practice/dsa/postfix-to-infix-conversion
"""

# =====================================================
# Solution:
# Approach: Scan postfix left to right and wrap each pair in parentheses.
# Pattern: A postfix operator follows both operands, with the right one on top.


class Solution:
    """
    Steps:
    - Push each operand when seen.
    - On an operator, pop right then left and push the fully parenthesized infix
      expression.

    Related: Postfix to Prefix Conversion.
    """

    # Convert postfix to infix with parentheses
    def post_to_infix(self, post_exp: str) -> str:
        # Initialize a stack for partial infix strings
        stack = []
        # Iterate over each character in the expression
        for ch in post_exp:
            # If operand, push it
            if 'a' <= ch <= 'z':
                stack.append(ch)
            else:
                # Pop right operand
                right = stack.pop()
                # Pop left operand
                left = stack.pop()
                # Combine with parentheses
                combined = f"({left}{ch}{right})"
                # Push back to stack
                stack.append(combined)
        # Final answer is on top of the stack
        return stack[-1]

# TC: O(n).
