"""
Prefix to Postfix Conversion

You are given a valid prefix expression consisting of binary operators and
single-character operands. Your task is to convert it into a valid postfix
expression.

Prefix (Polish) notation places the operator before operands.

Postfix (Reverse Polish) notation places the operator after operands.

Example 1:
    Input: expression = "+ab"
    Output: "ab+"

Example 2:
    Input: expression = "*+ab-cd"
    Output: "ab+cd-*"

Constraints:
    1 <= expression.length <= 10^4
    Expression contains only valid prefix characters (a-z, 0-9, +, -, *, /, ^)
    Expression is guaranteed to be a valid prefix expression

Worked example:
    1. Scan "-*abc" backward and push c, b, and a.
    2. The '*' pops a and b and builds "ab*".
    3. The '-' appends after that group and c, giving "ab*c-".

Source:
https://takeuforward.org/practice/dsa/prefix-to-postfix-conversion
"""

# =====================================================
# Solution:
# Approach: Scan prefix right to left and append each operator to its pair.
# Pattern: Postfix writes a subexpression's operator after both operands.


class Solution:
    """
    Steps:
    - Push operands in reverse scan order.
    - For each operator, pop left then right and push left + right + operator.

    Related: Prefix to Infix Conversion.
    """

    # Function to convert a prefix expression to a postfix expression
    def prefixToPostfix(self, s):
        # Create a stack to hold intermediate postfix expressions
        st = []
        # Traverse the prefix expression from right to left
        for c in reversed(s):
            # If the current character is an operand, push it to the stack
            if c.isalnum():
                st.append(c)
            # Otherwise, the character is an operator
            else:
                # Pop the first operand from the stack
                op1 = st.pop()
                # Pop the second operand from the stack
                op2 = st.pop()
                # Form a new postfix expression by placing the operator after
                # the operands
                st.append(op1 + op2 + c)
        # Return the final postfix expression stored at the top of the stack
        return st[-1]

# TC: O(n).
# SC: O(n).
