"""
Minimum Bit Flips to Convert Number

Given two integers start and goal. Flip the minimum number of bits of start
integer to convert it into goal integer.

A bits flip in the number val is to choose any bit in binary representation of
val and flipping it from either 0 to 1 or 1 to 0.

Example 1:
    Input: start = 10 , goal = 7
    Output: 3
    Explanation: The binary representation of 10 is "1010".
        The binary representation of 7 is "111".
        If we flip the underlined bits in binary representation of 10 then we
        will obtain our goal.

Example 2:
    Input: start = 3 , goal = 4
    Output: 3
    Explanation: The binary representation of 3 is "011".
        The binary representation of 4 is "100".
        So if we flip all the three bits of 3 then we will reach our goal
        number.

Constraints:
    1 <= start , end <= 10^9

Worked example:
    1. Start at 9 (1001) and aim for 6 (0110). Their XOR is 1111.
    2. Every set bit in the XOR marks a difference, so four flips are needed.

Source:
https://takeuforward.org/practice/dsa/minimum-bit-flips-to-convert-number
"""

# =====================================================
# Solution:
# Approach: XOR both numbers and count the differing bits.
# Pattern: XOR marks exactly the positions that require a flip.


class Solution:
    """
    Steps:
    - Compute start XOR goal.
    - Check each of the 32 bit positions by reading the lowest bit and shifting
      right.

    Related: Count the Number of Set Bits.
    """

    # Function to get the minimum
    # bit flips to convert number
    def minBitsFlip(self, start, goal):

        # Variable to store bits that
        # are different in both numbers
        num = start ^ goal

        # Variable to count
        # number of set bits
        count = 0

        for i in range(32):
            # Update count if the
            # rightmost bit is set
            count += (num & 1)

            # Shift the number every
            # time by 1 place
            num = num >> 1

        return count

# TC: O(1).
# SC: O(1).
