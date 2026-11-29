"""
Check if a Number is Odd or Not

Given a non-negative integer n, determine whether it is odd.

Return true if the number is odd, otherwise return false.

A number is odd if it is not divisible by 2 (i.e., n % 2 != 0).

Example 1:
    Input: n = 7
    Output: true
    Explanation: 7 is not divisible by 2. Hence, it is odd.

Example 2:
    Input: n = 0
    Output: false
    Explanation: 0 is divisible by 2. Hence, it is not odd.

Constraints:
    0 <= n <= 10^4

Worked example:
    1. Take n = 13 (1101 in binary). The lowest bit is 1.
    2. Both 13 modulo 2 and 1101 AND 0001 give 1. Return true.

Source:
https://takeuforward.org/practice/dsa/check-if-a-number-is-odd-or-not
"""

# =====================================================
# Solution 1:
# Approach: Check the remainder modulo 2.
# Pattern: An odd number has a remainder of 1 when divided by 2.


class Solution1:
    """
    Steps:
    - Compute n modulo 2.
    - Return true if the remainder is 1.

    Related: Check if the i-th bit is Set or Not.
    """

    # Function to check if a number is odd
    def isOdd(self, n: int) -> bool:
        # Return True if n modulo 2 is 1
        return n % 2 == 1

# TC: O(1).
# SC: O(1).

# =====================================================
# Solution 2:
# Approach: Check the least significant bit with AND.
# Pattern: Only the lowest binary bit contributes an odd place value.


class Solution:
    """
    Steps:
    - Mask n with 1.
    - Return true if the resulting bit equals 1.

    Related: Check if the i-th bit is Set or Not.
    """

    # Function to check if a number is odd using bitwise AND
    def isOdd(self, n: int) -> bool:
        # Return True if least significant bit is 1
        return n & 1 == 1

# TC: O(1).
# SC: O(1).
