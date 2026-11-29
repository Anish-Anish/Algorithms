"""
Check if the i-th bit is Set or Not

Given two integers n and i, return true if the i-th bit in the binary
representation of n (counting from the least significant bit, 0-indexed) is set
(i.e., equal to 1). Otherwise, return false.

Example 1:
    Input: n = 5, i = 0
    Output: true
    Explanation: Binary representation of 5 is 101. The 0-th bit from LSB is set
        (1).

Example 2:
    Input: n = 10, i = 1
    Output: true
    Explanation: Binary representation of 10 is 1010. The 1-st bit from LSB is
        set (1).

Constraints:
    1 <= n <= 10^9
    0 <= i <= 31

Worked example:
    1. Take n = 12 (1100 in binary) and i = 2. The bit mask is 0100.
    2. 1100 AND 0100 equals 0100, which is nonzero. Return true.

Source:
https://takeuforward.org/practice/dsa/check-if-the-i-th-bit-is-set-or-not
"""

# =====================================================
# Brute:
# Approach: Convert to a binary string and index from the right.
# Pattern: Text conversion helps when the digit at one position is needed.


class SolutionBrute:
    """
    Steps:
    - Convert n to binary and strip the prefix.
    - Return false if i is out of range. Otherwise read position -(i + 1).

    Related: Count the Number of Set Bits.
    """

    # Function to check if the i-th bit of number n is set (1)
    def checkIthBit(self, n, i):
        # Convert the number into binary string representation (strip '0b'
        # prefix)
        binary = bin(n)[2:]

        # If the bit index is greater than the length of the binary string, the
        # bit is 0
        if i >= len(binary):
            return False

        # Return True if the i-th bit is 1, otherwise False
        return binary[-(i + 1)] == '1'

# TC: O(log n).
# SC: O(log n).

# =====================================================
# Optimal:
# Approach: Bitwise AND with a one-bit mask.
# Pattern: A mask with one set bit isolates the bit at the target position.


class Solution:
    """
    Steps:
    - Shift 1 left by i to build the mask.
    - Return whether the AND of n and the mask is nonzero.

    Related: Count the Number of Set Bits.
    """

    # Function to check if the i-th bit of number n is set (1)
    def checkIthBit(self, n, i):
        # Check if the i-th bit is set using bitwise AND operation
        # If the i-th bit is 1, the result will be non-zero
        return (n & (1 << i)) != 0

# TC: O(1).
# SC: O(1).
