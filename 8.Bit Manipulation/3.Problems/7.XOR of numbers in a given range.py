"""
XOR of numbers in a given range

Given two integers L and R. Find the XOR of the elements in the range [L , R].

Example 1:
    Input: L = 3 , R = 5
    Output: 2
    Explanation: answer = (3 ^ 4 ^ 5) = 2.

Example 2:
    Input: L = 1, R = 3
    Output: 0
    Explanation: answer = (1 ^ 2 ^ 3) = 0.

Constraints:
    1 <= L <= R <= 10^9

Worked example:
    1. For L = 4 and R = 6, the prefix XOR through 6 is 6 + 1 = 7, since 6
       modulo 4 is 2.
    2. The prefix through 3 is zero. XOR the two prefixes to get 7.

Source:
https://takeuforward.org/practice/dsa/xor-of-numbers-in-a-given-range
"""

# =====================================================
# Brute:
# Approach: XOR every integer in the inclusive range.
# Pattern: Direct accumulation works for a short range.


class SolutionBrute:
    """
    Steps:
    - Start the result at zero.
    - XOR every integer from L through R into the result.

    Related: Single Number - I.
    """

    # Function to find the XOR
    # of numbers from L to R
    def findRangeXOR(self, l, r):

        # To store the XOR of numbers
        ans = 0

        # XOR all the numbers
        for i in range(l, r + 1):
            ans ^= i

        # Return the result
        return ans

# TC: O(N).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Cancel two prefix XORs using a repeating four-value pattern.
# Pattern: Prefix XOR through n depends only on n modulo 4 and n itself.


class Solution:
    """
    Steps:
    - Compute XOR from zero through R and through L - 1 using the four cases.
    - XOR the two prefixes so their shared elements cancel.

    Related: Single Number - I.
    """

    # Function to find the XOR
    # of numbers from 1 to n
    def XORtillN(self, n):
        if n % 4 == 1:
            return 1
        if n % 4 == 2:
            return n + 1
        if n % 4 == 3:
            return 0
        return n

    # Function to find the XOR
    # of numbers from L to R
    def findRangeXOR(self, l, r):
        return self.XORtillN(l - 1) ^ self.XORtillN(r)

# TC: O(1).
# SC: O(1).
