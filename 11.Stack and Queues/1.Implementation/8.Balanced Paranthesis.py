"""
Balanced Paranthesis

Given string str containing just the characters '(', ')', '{', '}', '[' and ']',
check if the input string is valid and return true if the string is balanced
otherwise return false.

Example 1:
    Input: str = “()[{}()]”
    Output: True
    Explanation: As every open bracket has its corresponding close bracket.
        Match parentheses are in correct order hence they are balanced.

Example 2:
    Input: str = “[()”
    Output: False
    Explanation: As ‘[‘ does not have ‘]’ hence it is not valid and will return
        false.

Constraints:
    1 <= str.length <= 10^4
    str consists of parentheses only '()[]{}'.

Worked example:
    1. For "{[()]}", push the unmatched openers '{', '[', and '(' in that order.
    2. The ')' matches the top, then ']' and '}' match the two remaining
       openers.
    3. The stack is empty at the end, so the string is balanced.

Source:
https://takeuforward.org/practice/dsa/balanced-paranthesis
"""

# =====================================================
# Solution:
# Approach: Stack of unmatched opening brackets.
# Pattern: A closing bracket must match the most recent unmatched opener.


class Solution:
    """
    Steps:
    - Push each opener and compare each closer with the stack top.
    - Reject a mismatch or an empty stack on a closer. Require an empty stack at
      the end.

    Related: Infix to Postfix Conversion.
    """

    # Function to match the opening
    # and closing brackets
    def isMatched(self, open, close):

        # Match
        if((open == '(' and close == ')') or
           (open == '[' and close == ']') or
           (open == '{' and close == '}')
        ):
            return True

        # Mismatch
        return False

    # Function to check if the
    # string is valid
    def isValid(self, str):

        # Initialize a stack
        st = []

        # Start iterating on the string
        for i in range(len(str)):

            # If an opening bracket is found
            if str[i] == '(' or str[i] == '[' or str[i] == '{':

                # Push on top of stack
                st.append(str[i])

            # Else if a closing bracket is found
            else:
                # Return false if stack is empty
                if not st:
                    return False

                # Get the top element from stack
                ch = st[-1]
                st.pop()

                # If the opening and closing brackets
                # are not matched, return false
                if not self.isMatched(ch, str[i]):
                    return False

        # If stack is empty, the
        # string is valid, else invalid
        return not st

# TC: O(N).
# SC: O(N).
