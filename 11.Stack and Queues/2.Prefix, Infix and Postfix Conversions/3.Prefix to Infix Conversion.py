"""
Prefix to Infix Conversion

You are given a valid arithmetic expression in prefix notation. Your task is to
convert it into a fully parenthesized infix expression.

Prefix notation (also known as Polish notation) places the operator before its
operands. In contrast, infix notation places the operator between operands.

Your goal is to convert the prefix expression into a valid fully parenthesized
infix expression.

Example 1:
    Input: expression = "+ab"
    Output: "(a+b)"

Example 2:
    Input: expression = "*+ab-cd"
    Output: "((a+b)*(c-d))"

Constraints:
    1 <= expression.length <= 10^4
    Expression contains Valid binary operators: +, -, *, /, ^
    Expression contains Valid operands: lowercase letters (a-z) or digits (0-9)
    Expression contains The input is guaranteed to be a valid prefix expression.

Worked example:
    1. Scan "-*abc" from right to left and push c, b, then a.
    2. The '*' combines a and b into "(a*b)".
    3. The '-' then combines that expression with c, giving "((a*b)-c)".

Source:
https://takeuforward.org/practice/dsa/prefix-to-infix-conversion
"""

# =====================================================
# Solution:
# Approach: Scan prefix right to left with a stack of subexpressions.
# Pattern: A reverse prefix scan sees both operands before their operator.


class Solution:
    """
    Steps:
    - Push operands while scanning backward.
    - On an operator, pop left then right and push the parenthesized
      combination.

    Related: Prefix to Postfix Conversion.
    """

    # Convert prefix to infix
    def prefixToInfix(self, s):
        # Stack to hold partial expressions
        st = []
        # Traverse prefix expression from right to left
        for c in reversed(s):
            # If character is operand
            if c.isalnum():
                st.append(c)
            # Otherwise it is operator
            else:
                # Pop first operand
                op1 = st.pop()
                # Pop second operand
                op2 = st.pop()
                # Form new parenthesized expression
                st.append("(" + op1 + c + op2 + ")")
        # Return final infix expression
        return st[-1]

# TC: O(n).
# SC: O(n).
