"""
Infix to Prefix Conversion

Given a valid arithmetic expression in infix notation, return its equivalent
prefix (Polish) notation.

The expression can contain:

lowercase letters a–z as operands

the four binary operators + - * /

and round parentheses ( ) that enforce evaluation order

No whitespace appears in the input.

The input is guaranteed to be syntactically correct (parentheses are balanced,
every operator has two operands, etc.).

Example 1:
    Input: "(a+b)*c"
    Output: "*+abc"
    Explanation:
        Infix : (a + b) * c
        Prefix : * + a b c

Example 2:
    Input: "a+b*c"
    Output: "+a*bc"
    Explanation:
        Infix : a + (b * c)
        Prefix : + a * b c

Constraints:
    1 <= infix.length <= 1000
    infix contains only characters {a–z, +, -, *, /, (, )}.
    The expression is valid.

Worked example:
    1. For "(a+b)*c-d", addition is grouped before multiplication.
    2. Place '+' before a and b, then '*' before that group and c.
    3. Place '-' before the product and d, giving "-*+abcd".

Source:
https://takeuforward.org/practice/dsa/infix-to-prefix-conversion
"""

# =====================================================
# Solution:
# Approach: Reverse the input, swap parentheses, then reverse a postfix pass.
# Pattern: Reversing the scan reverses the tie rule for equal precedence.


class Solution:
    """
    Steps:
    - Reverse the expression and exchange left and right parentheses.
    - Run a postfix scan that keeps equal-priority operators on the stack, then
      reverse its output.

    Related: Infix to Postfix Conversion.
    """

    # Function to return precedence of an operator
    def precedence(self, op):
        # '+' and '-' have precedence 1
        if op in '+-':
            return 1
        # '*' and '/' have precedence 2
        if op in '*/':
            return 2
        # Other characters have precedence 0
        return 0

    # Function to convert infix to prefix
    def infix_to_prefix(self, s: str) -> str:
        # Reverse input string
        str_rev = s[::-1]
        # Swap '(' and ')'
        str_rev = str_rev.replace('(', '#').replace(')', '(').replace('#', ')')

        # Stack to store operators
        st = []
        # List to store result
        res = []

        # Traverse each character in reversed string
        for c in str_rev:
            # If character is operand
            if c.isalpha():
                res.append(c)
            # If character is opening parenthesis
            elif c == '(':
                st.append(c)
            # If character is closing parenthesis
            elif c == ')':
                # Pop operators until '('
                while st and st[-1] != '(':
                    res.append(st.pop())
                st.pop()
            # If character is operator
            else:
                # Pop operators with higher precedence
                while st and self.precedence(st[-1]) > self.precedence(c):
                    res.append(st.pop())
                st.append(c)

        # Pop remaining operators
        while st:
            res.append(st.pop())

        # Reverse result to get prefix
        return ''.join(res[::-1])

# TC: O(n).
# SC: O(n).
