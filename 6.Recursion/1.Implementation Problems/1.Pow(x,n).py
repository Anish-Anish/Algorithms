"""
Pow(x,n)

Implement the power function pow(x, n) , which calculates x raised to the power
n (x^n).

Note : In output print 6 digits places after decimal point.

Example 1:
    Input: x = 2.0000 , n = 10
    Output: 1024.0000
    Explanation:
        Answer = 2^10 => 1024.

Example 2:
    Input: x = 2.0000 , n = -2
    Output: 0.2500
    Explanation:
        Answer = 2^(-2) = 1/4 => 0.25.

Constraints:
    -100.0 <= x <= 100.0
    -2^31 <= n <= 2^31 - 1
    -10^4 <= x^n <= 10^4
    Either x is not zero or n>0.
    n is an integer.

Worked example:
    1. For x = 2 and n = -5, the brute approach multiplies 1 by 1/2 five times.
    2. The optimal approach squares and halves to get 2^5 = 2 * (2^2)^2 = 32.
    3. Both approaches return 1 / 32, which is 0.03125.

Source: https://takeuforward.org/practice/dsa/pow(x%2Cn)
"""

# =====================================================
# Brute:
# Approach: Repeated multiplication with sign handling.
# Pattern: A small exponent lets you count factors directly.


class SolutionBrute:
    """
    Steps:
    - For a negative exponent, replace the base with its reciprocal.
    - Multiply by that base once per unit of the absolute exponent.

    Related: Count Good Numbers.
    """

    def myPow(self, x, n):
        # Base case: any number to the power of 0 is 1
        if n == 0 or x == 1.0:
            return 1

        temp = n  # to avoid integer overflow

        # Handle negative exponents
        if n < 0:
            x = 1 / x
            temp = -1 * n

        ans = 1

        for i in range(temp):
            # Multiply ans by x for n times
            ans *= x
        return ans

# TC: O(abs(n)).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Recursive exponentiation by squaring.
# Pattern: An even exponent can be halved by squaring the base.


class Solution:
    """
    Steps:
    - Handle zero and one as base cases.
    - Square the base and halve an even exponent; peel off one factor when odd.
    - For a negative exponent, take the reciprocal of the positive power.

    Related: Count Good Numbers.
    """

    # Function to calculate power of 'x' raised to 'n'
    def power(self, x, n):
        # Base case: anything raised to 0 is 1
        if n == 0:
            return 1.0

        # Base case: anything raised to 1 is itself
        if n == 1:
            return x

        # If 'n' is even
        if n % 2 == 0:
            # Recursive call: (x * x), n / 2
            return self.power(x * x, n // 2)

        # If 'n' is odd
        return x * self.power(x, n - 1)

    def myPow(self, x, n):
        # Convert n to long long to avoid overflow
        num = n

        # If n is negative
        if num < 0:
            # Calculate the power of -n and take reciprocal
            return 1.0 / self.power(x, -num)

        # If n is non-negative
        return self.power(x, num)

# TC: O(log(abs(n) + 1)).
# SC: O(log(abs(n) + 1)) stack.
