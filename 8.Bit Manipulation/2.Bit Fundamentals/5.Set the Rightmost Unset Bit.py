"""
Set the Rightmost Unset Bit

You are given a positive integer n.

Your task is to set the rightmost unset bit (0 bit) in the binary representation
of n.

Setting a bit means changing it from 0 to 1. Return the resulting integer after
performing the operation.

Example 1:
    Input: n = 10
    Output: 11
    Explanation: 10 is 1010 in binary. The rightmost 0 bit is set to 1,
        producing 1011, which is 11.

Example 2:
    Input: n = 13
    Output: 15
    Explanation: 13 is 1101. Its rightmost unset bit is changed to 1: 1101 ->
        1111. Therefore, the result is 15.

Constraints:
    1 <= n <= 10^9

Worked example:
    1. Take n = 23 (10111 in binary). The three lowest bits are already set.
    2. The first zero is at position 3. Setting it gives 11111, or 31.

Source:
https://takeuforward.org/practice/dsa/set-the-rightmost-unset-bit
"""

# =====================================================
# Brute Force:
# Approach: Scan from the right and set the first zero bit.
# Pattern: A single shifted bit can switch the first zero found by a scan.


class SolutionBruteForce:
    """
    Steps:
    - Check the lowest bit and shift right across trailing ones.
    - Set the first zero with OR, or return n if all its bits were ones.

    Related: Count the Number of Set Bits.
    """

    # Returns n after setting its rightmost unset bit.
    def setRightmostUnsetBit(self, n: int) -> int:
        current: int = n
        position: int = 0

        # Inspect each existing bit from right to left.
        while current > 0:
            # The current least significant bit is unset, so set the matching
            # original position.
            if (current & 1) == 0:
                return n | (1 << position)

            # The current bit is set, so move to the next existing bit.
            current = current >> 1
            position += 1

        # No existing bit was unset, so the value remains unchanged.
        return n

# TC: O(log N).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Combine n and n + 1 with bitwise OR.
# Pattern: Adding one turns the first zero above the trailing ones into a one.


class Solution:
    """
    Steps:
    - Check n & (n + 1) for an all-ones input and return n in that case.
    - Otherwise OR n with n + 1 to retain its existing ones and set the new bit.

    Related: Count the Number of Set Bits.
    """

    # Returns n after setting its rightmost unset bit.
    def setRightmostUnsetBit(self, n: int) -> int:
        # All bits in the existing binary representation are already set.
        if (n & (n + 1)) == 0:
            return n

        # Adding one turns the target unset bit into a set bit.
        next_value: int = n + 1

        # Bitwise OR keeps original set bits and includes the target bit.
        return n | next_value

# TC: O(1).
# SC: O(1).
