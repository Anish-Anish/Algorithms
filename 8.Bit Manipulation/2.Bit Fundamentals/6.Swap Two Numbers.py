"""
Swap Two Numbers

Given two integers a and b, swap them in-place using only 2 variables (without
using a temporary variable).

Can you solve it using:

Arithmetic operations?

Bitwise XOR?

Example 1:
    Input: a = 5, b = 10
    Output: a = 10, b = 5

Example 2:
    Input: a = -100, b = -200
    Output: a = -200, b = -100

Constraints:
    10^9 <= a, b <= 10^9

Worked example:
    1. Start with a = 7 and b = 3. The first XOR stores 4 in a.
    2. 4 XOR 3 gives 7 in b. Then 4 XOR 7 gives 3 in a. Return (3, 7).

Source:
https://takeuforward.org/practice/dsa/swap-two-numbers
"""

# =====================================================
# Solution 1:
# Approach: Swap using addition and subtraction.
# Pattern: The sum minus either original value recovers the other.


class Solution1:
    """
    Steps:
    - Store a + b in a.
    - Subtract the original b from the sum to recover the original a, then
      recover the original b.

    Related: Single Number - I.
    """

    # Function to swap two integers using arithmetic operations
    def swap(self, a: int, b: int) -> (int, int):
        # Add both numbers and store in a
        a = a + b
        # Subtract b from a to get original a in b
        b = a - b
        # Subtract new b from a to get original b in a
        a = a - b
        return a, b

# TC: O(1).
# SC: O(1).

# =====================================================
# Solution 2:
# Approach: Swap using three XOR operations.
# Pattern: XOR with a value twice cancels it, so each original can be recovered.


class Solution:
    """
    Steps:
    - Store a XOR b in a.
    - XOR the mixture with each original in turn to recover the values in
      swapped positions.

    Related: Single Number - I.
    """

    # Function to swap two integers using XOR
    def swap(self, a: int, b: int) -> (int, int):
        # XOR a and b, store in a
        a = a ^ b
        # XOR new a with b to get original a in b
        b = a ^ b
        # XOR a with new b to get original b in a
        a = a ^ b
        return a, b

# TC: O(1).
# SC: O(1).
