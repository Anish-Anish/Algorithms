"""
Infix to Postfix Conversion

You are given a string expression representing a valid infix mathematical
expression. Your task is to convert this expression into its equivalent postfix
notation, also known as Reverse Polish Notation (RPN).

The expression may include:

Operands: single lowercase English letters (a to z) or single-digit numbers (0
to 9)

Binary operators: +, -, *, /, ^

Parentheses: ( and ) to indicate grouping and precedence

Operator precedence (from highest to lowest):

^ (exponentiation)

*, / (multiplication and division)

+, - (addition and subtraction)

Associativity:

^ is right-associative

All other operators are left-associative

Parentheses override standard precedence

You must return the corresponding postfix expression as a string.

The result must not contain any spaces or separators between characters.

Example 1:
    Input: expression = "a+b*c"
    Output: "abc*+"
    Explanation:
        Multiplication has higher precedence than addition, so b * c is
        evaluated first, then added to a.

Example 2:
    Input: expression = "(a+b)*c"
    Output: "ab+c*"
    Explanation:
        The parentheses ensure that a + b is evaluated before multiplying with
        c.

Constraints:
    1 <= expression.length <= 10^4
    The expression is syntactically valid and properly parenthesized
    Operands are always single characters
    No whitespace appears in the input or output
    All operators are binary

Worked example:
    1. For "a+b*c-d", emit a, b, and c as they are read.
    2. When '-' arrives, emit the pending '*' first, then '+'.
    3. Emit d and flush the final '-'. The postfix form is "abc*+d-".

Source:
https://takeuforward.org/practice/dsa/infix-to-postfix-conversion
"""

# =====================================================
# Solution:
# Approach: Operator stack with precedence and associativity checks.
# Pattern: Operands can emit immediately while operators wait for both operands.


class Solution:
    """
    Steps:
    - Emit operands in scan order and keep pending operators on a stack.
    - Pop higher precedence first, pop equal precedence only for
      left-associative operators, and flush groups at closing parentheses.

    Related: Infix to Prefix Conversion.
    """

    # Return precedence of operators
    def precedence(self, op):
        if op == '+' or op == '-':
            return 1
        if op == '*' or op == '/':
            return 2
        if op == '^':
            return 3
        return 0

    # Check if operator is right associative
    def isRightAssociative(self, op):
        return op == '^'

    # Check if character is operator
    def isOperator(self, c):
        return c in ['+', '-', '*', '/', '^']

    # Convert infix to postfix
    def infixToPostfix(self, s):
        # Initialize output string
        result = ""
        # Initialize stack for operators
        st = []

        for c in s:
            # If operand, add to output
            if c.isalnum():
                result += c
            # If '(', push to stack
            elif c == '(':
                st.append(c)
            # If ')', pop till '('
            elif c == ')':
                while st and st[-1] != '(':
                    result += st.pop()
                st.pop()
            # If operator
            elif self.isOperator(c):
                while st and st[-1] != '(' and \
                      (self.precedence(st[-1]) > self.precedence(c) or \
                      (self.precedence(st[-1]) == self.precedence(c)
                       and not self.isRightAssociative(c))):
                    result += st.pop()
                st.append(c)

        # Pop remaining operators
        while st:
            result += st.pop()

        return result

# TC: O(n).
# SC: O(n).
