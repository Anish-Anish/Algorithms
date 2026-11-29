"""
Valid Parenthesis Checker

Find the validity of an input string s that only contains the letters '(', ')'
and '*'.

A string entered is legitimate if

Any left parenthesis '(' must have a corresponding right parenthesis ')'.

Any right parenthesis ')' must have a corresponding left parenthesis '('.

Left parenthesis '(' must go before the corresponding right parenthesis ')'.

'*' could be treated as a single right parenthesis ')' or a single left
parenthesis '(' or an empty string "".

Example 1:
    Input: s = (*))
    Output: true
    Explanation: The * can be replaced by an opening '(' bracket. The string
        after replacing the * mark is "(())" and is a valid string.

Example 2:
    Input: s = *(()
    Output: false
    Explanation: The * replaced with any bracket does not form a valid string.

Constraints:
    1 <= s.length <= 10^4
    s consist of only '(', ')', '*'.

Worked example:
    1. For s = "(*()", after the first '(' the open-count range is [1, 1].
    2. The star widens it to [0, 2]. The final '()' moves it to [1, 3] and back
       to [0, 2].
    3. Zero is feasible. Replacing the star with ')' gives "()()".

Source:
https://takeuforward.org/practice/dsa/valid-paranthesis-checker
"""

# =====================================================
# Brute:
# Approach: Memoized recursion over position and unmatched opens.
# Pattern: Different wildcard choices can lead to the same position and balance.


class SolutionBrute:
    """
    Steps:
    - Track the count of unmatched opening brackets and branch on the three
      meanings of a star.
    - Reject negative counts and memoize each position and count.

    Related: Jump Game - I.
    """

    # Helper function to recursively check
    # if the string is valid or not
    def checkValid(self, ind, count, s, dp):
        # Base case
        if count < 0: return False
        # Base case
        if ind == len(s):
            return count == 0

        # If already computed, return the value directly
        if dp[ind][count] != -1: return dp[ind][count]

        ans = False

        # If the current index has '('
        if s[ind] == '(':
            ans = self.checkValid(ind+1, count+1, s, dp)
        # If the current index has ')'
        elif s[ind] == ')':
            ans = self.checkValid(ind+1, count-1, s, dp)

        # else if the current index has '*'
        else:
            for i in range(-1, 2):
                ans = ans or self.checkValid(ind+1, count+i, s, dp)

        # Store the value in DP and return the value
        dp[ind][count] = ans
        return ans

    # Function to check if the given string is valid
    def isValid(self, s):
        n = len(s)

        # DP table
        dp = [[-1] * n for _ in range(n)]
        return self.checkValid(0, 0, s, dp)

# TC: O(N2).
# SC: O(N2).

# =====================================================
# Optimal:
# Approach: Track the minimum and maximum possible open counts.
# Pattern: A wildcard widens a contiguous range of feasible balances.


class Solution(object):
    """
    Steps:
    - Update the two bounds for each character, flooring the minimum at zero.
    - Reject if the maximum falls below zero. At the end, require the minimum to
      be zero.

    Related: Jump Game - I.
    """

    def isValid(self, s):
        minOpen, maxOpen = 0, 0
        for c in s:
            if c == '(':
                minOpen += 1 # Treat as opening
                maxOpen += 1 # Treat as opening
            elif c == ')':
                minOpen -= 1 # Treat as closing
                maxOpen -= 1 # Treat as closing
            elif c == '*':
                minOpen -= 1 # Treat as closing
                maxOpen += 1 # Treat as opening
            if maxOpen < 0:
                return False # More closing parentheses than opening
            if minOpen < 0:
                minOpen = 0 # Reset minOpen if negative
        return minOpen == 0 # Check if balanced

# TC: O(N).
# SC: O(1).
