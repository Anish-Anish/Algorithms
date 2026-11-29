"""
Count the Number of Set Bits

Given an integer n, return the number of set bits (1s) in its binary
representation.

Can you solve it in O(log n) time complexity?

Example 1:
    Input: n = 5
    Output: 2
    Explanation: The binary representation of 5 is 101, which has 2 set bits.

Example 2:
    Input: n = 15
    Output: 4
    Explanation: The binary representation of 15 is 1111, which has 4 set bits.

Constraints:
    0 <= n <= 10^9

Worked example:
    1. Take n = 22 (10110 in binary). The set bits are at positions 1, 2, and 4.
    2. Clearing the lowest set bit gives 10100, then 10000, then 00000. Count 3
       removals.

Source:
https://takeuforward.org/practice/dsa/count-the-number-of-set-bits
"""

# =====================================================
# Brute:
# Approach: Read the lowest bit and shift right repeatedly.
# Pattern: Shifting lets each bit become the lowest bit once.


class SolutionBrute:
    """
    Steps:
    - Add n & 1 to the count.
    - Shift right one bit and repeat until n is zero.

    Related: Check if a Number is Power of 2 or Not.
    """

    # Function to count the number of set bits (1s) in the binary representation
    # of n
    def countSetBits(self, n):
        count = 0  # Variable to store the count of set bits

        # Step 1: Count the number of set bits using bitwise operations
        while n > 0:
            count += (n & 1)  # Check if the least significant bit is set (1)
            n >>= 1  # Right shift n by 1 to process the next bit

        # Step 2: Return the count of set bits
        return count

# TC: O(log n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Clear the lowest set bit once per iteration.
# Pattern: When counting set bits, clearing one at a time skips all zero bits.


class Solution:
    """
    Steps:
    - Replace n with n & (n - 1).
    - Count each removal and stop when n becomes zero.

    Related: Check if a Number is Power of 2 or Not.
    """

    # Function to count the number of set bits (1s) in the binary representation
    # of n using Brian Kernighan's Algorithm
    def countSetBits(self, n):
        count = 0  # Variable to store the count of set bits

        # Step 1: While n is non-zero, turn off the rightmost set bit
        while n:
            n &= (n - 1)  # Turn off the rightmost set bit
            count += 1  # Increment the count

        # Step 2: Return the count of set bits
        return count

# TC: O(k).
# SC: O(1).
