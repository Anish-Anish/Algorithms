"""
Count Good Numbers

A digit string is considered good if the digits at even indices (0-based) are
even digits (0, 2, 4, 6, 8) and the digits at odd indices are prime digits (2,
3, 5, 7).

Given an integer n, return the total number of good digit strings of length n.
As the result may be large, return it modulo 109 + 7.

A digit string is a string consisting only of the digits '0' through '9'. It may
contain leading zeros.

Example 1:
    Input: n = 1
    Output: 5
    Explanation:
        Only one index (0) → must be even.
        Valid strings: "0", "2", "4", "6", "8"

Example 2:
    Input: n = 2
    Output: 20
    Explanation:
        Index 0: 5 options (even digits)
        Index 1: 4 options (prime digits)
        Total: 5 * 4 = 20

Constraints:
    1 <= n <= 10^15

Worked example:
    1. For n = 3, indices 0 and 2 each have five even digit choices.
    2. Index 1 has four prime digit choices. The answer is 5 * 4 * 5 = 100.

Source: https://takeuforward.org/practice/dsa/count-good-numbers
"""

# =====================================================
# Solution:
# Approach: Count choices by index parity and use modular powers.
# Pattern: Independent slots multiply, even when n is too large to iterate.


class Solution:
    """
    Steps:
    - There are five choices for each even index and four for each odd index.
    - Compute both powers modulo 10^9 + 7 by squaring, then multiply.

    Related: Pow(x,n).
    """

    # Modulo value for large numbers
    MOD = 10**9 + 7

    # Function to calculate (base^exp) % MOD using fast exponentiation
    def modPow(self, base, exp):
        # Initialize result to 1
        result = 1
        # Take modulo of base
        base %= self.MOD
        # Loop until exponent becomes 0
        while exp > 0:
            # If exponent is odd, multiply result with base
            if exp % 2 == 1:
                result = (result * base) % self.MOD
            # Square the base
            base = (base * base) % self.MOD
            # Divide exponent by 2
            exp //= 2
        # Return final result
        return result

    # Function to count total good numbers of length n
    def countGoodNumbers(self, n: int) -> int:
        # Calculate number of even positions
        even_positions = (n + 1) // 2
        # Calculate number of odd positions
        odd_positions = n // 2
        # Compute total good numbers modulo MOD
        res = (
            self.modPow(5, even_positions) * self.modPow(4, odd_positions)
        ) % self.MOD
        # Return result
        return res

# TC: O(log n).
# SC: O(1).
