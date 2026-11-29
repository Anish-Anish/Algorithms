"""
Postfix to Prefix Conversion

You are given a valid postfix expression as a string, where:

Operands are single lowercase English letters ('a' to 'z')

Operators are binary: '+', '-', '*', '/'

The expression contains no spaces and is guaranteed to be valid.

Write a function to convert the postfix expression into a prefix expression,
also as a string without spaces.

Example 1:
    Input: expression = "ab+"
    Output: "+ab"
    Explanation: Postfix -> Prefix

Example 2:
    Input: expression = "abc*+d-"
    Output: "-+a*bcd"

Constraints:
    1 <= len(postfix) <= 1000
    The postfix expression is valid (no need to validate correctness)
    Operands are lowercase letters (a-z)
    Operators are binary: +, -, *, /

Worked example:
    1. For "ab*c-", push a and b, then use '*' to create "*ab".
    2. Push c. At '-', pop c and "*ab" in that order.
    3. Put '-' before the left and right groups to obtain "-*abc".

Source:
https://takeuforward.org/practice/dsa/postfix-to-prefix-conversion
"""

# =====================================================
# Solution:
# Approach: Scan postfix left to right and prepend each operator to its pair.
# Pattern: Postfix reveals both operands before the next prefix group is built.


class Solution:
    """
    Steps:
    - Push operands and pop right then left when meeting an operator.
    - Push the operator followed by the left and right expressions.

    Related: Postfix to Infix Conversion.
    """

    # Function to convert postfix to prefix
    def postToPre(self, postfix: str) -> str:
        stack = []

        # Traverse the postfix expression from left to right
        for c in postfix:
            # If the character is an operand, push it to the stack
            if c.isalnum():
                stack.append(c)
            else:
                # Pop two operands from the stack
                op2 = stack.pop()
                op1 = stack.pop()

                # Form the new prefix expression and push back to stack
                stack.append(c + op1 + op2)

        # The final element in the stack is the result
        return stack[-1]

# TC: O(n²).
# SC: O(n).
