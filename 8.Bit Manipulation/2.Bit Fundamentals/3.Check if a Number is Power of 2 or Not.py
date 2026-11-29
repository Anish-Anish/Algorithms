"""
Check if a Number is Power of 2 or Not

Given an integer n, return true if it is a power of two. Otherwise, return
false.

An integer n is a power of two if there exists an integer x such that n == 2^x.

You must solve it without using loops or recursion.

Example 1:
    Input: n = 1
    Output: true
    Explanation: 2^0 = 1

Example 2:
    Input: n = 16
    Output: true
    Explanation: 2^4 = 16

Constraints:
    -2^31 <= n <= 2^31 - 1

Worked example:
    1. Take n = 8 (1000 in binary). Subtracting 1 gives 0111.
    2. 1000 AND 0111 equals 0000. Since 8 is positive, return true.

Source:
https://takeuforward.org/practice/dsa/check-if-a-number-is-power-of-2-or-not
"""

# =====================================================
# Solution:
# Approach: Clear the lowest set bit and check for zero.
# Pattern: A positive power of two has exactly one set bit.


class Solution:
    """
    Steps:
    - Reject nonpositive integers.
    - Compute n & (n - 1). A zero result means the one set bit was cleared.

    Related: Count the Number of Set Bits.
    """

    # Function to check if a number is a power of two
    def isPowerOfTwo(self, n):
        # Check if n is greater than 0 and has only one bit set
        return n > 0 and (n & (n - 1)) == 0

# TC: O(1).
# SC: O(1).
