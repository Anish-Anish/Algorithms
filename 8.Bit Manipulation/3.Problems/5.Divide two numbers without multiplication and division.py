"""
Divide two numbers without multiplication and division

Given the two integers, dividend and divisor. Divide without using the mod,
division, or multiplication operators and return the quotient.

The fractional portion of the integer division should be lost as it truncates
toward zero.

As an illustration, 8.345 and -2.7335 would be reduced to 8 and -2 respectively.

Note: Assume we are dealing with an environment that could only store integers
within the 32-bit signed integer range: [-2^31, 2^31 - 1]. For this problem, if
the quotient is strictly greater than 2^31 - 1, then return 2^31 - 1, and if the
quotient is strictly less than -2^31, then return -2^31.

Example 1:
    Input: Dividend = 10 , Divisor = 3
    Output: 3
    Explanation: 10/3 = 3.33 , truncated to 3.

Example 2:
    Input: Dividend = 7 , Divisor = -3
    Output: -2
    Explanation: 7/-3 = -2.33 , truncated to -2.

Constraints:
    -2^31 <= dividend , divisor <= 2^31 - 1
    divisor != 0

Worked example:
    1. For 29 divided by -4, work with magnitudes 29 and 4.
    2. Subtract 16, 8, and 4, leaving 1. Their quotient contributions are 4, 2,
       and 1.
    3. The magnitude is 7. Apply the negative sign to return -7.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Bit Manipulation / Problems
"""

# =====================================================
# Brute:
# Approach: Repeated subtraction of the divisor magnitude.
# Pattern: Each complete subtraction adds one to the quotient magnitude.


class SolutionBrute:
    """
    Steps:
    - Handle the shortcut and overflow cases, then work with absolute values.
    - Subtract the divisor until the remainder is smaller. Apply the sign and
      clamp.

    Related: Check if the i-th bit is Set or Not.
    """

    def divide(self, dividend: int, divisor: int) -> int:
        # Base case: both numbers equal
        if dividend == divisor:
            return 1

        # Handle overflow (-2^31 / -1)
        if dividend == -2**31 and divisor == -1:
            return 2**31 - 1

        # Dividing by 1 returns the number itself
        if divisor == 1:
            return dividend

        # Determine the sign of the result
        isPositive = not ((dividend >= 0 and divisor < 0) or
                          (dividend < 0 and divisor > 0))

        # Take absolute values
        n = abs(dividend)
        d = abs(divisor)

        # Variable to store result
        ans = 0

        # Brute-force loop: repeatedly subtract divisor
        while n >= d:

            # Subtract divisor from dividend
            n -= d

            # Increment quotient
            ans += 1

        # Check for overflow
        if ans > 2**31 - 1:
            return (2**31 - 1) if isPositive else -2**31

        # Apply sign and return
        return ans if isPositive else -ans

# TC: O(dividend).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Subtract the largest shifted divisor that fits.
# Pattern: Left shifts provide power-of-two multiples of the divisor.


class Solution:
    """
    Steps:
    - Compute the magnitudes and sign.
    - Subtract the largest shifted divisor that fits, adding its power of two to
      the quotient. Apply the sign and bounds.

    Related: Check if the i-th bit is Set or Not.
    """

    # Function to divide two numbers
    # without multiplication and division
    def divide(self, dividend, divisor):

        # Edge cases
        if dividend == divisor:
            return 1
        if dividend == -2**31 and divisor == -1:
            return 2**31 - 1
        if divisor == 1:
            return dividend

        # Variable to store the sign of result
        isPositive = True

        # Updating the sign of quotient
        if dividend >= 0 and divisor < 0:
            isPositive = False
        elif dividend <= 0 and divisor > 0:
            isPositive = False

        # Storing absolute dividend & divisor
        n = abs(dividend)
        d = abs(divisor)

        # Variable to store the answer
        ans = 0

        # Looping while dividend is
        # greater than equal to divisor
        while n >= d:
            count = 0

            # Finding the required
            # largest power of 2
            while n >= (d << (count + 1)):
                count += 1

            # Updating the answer & dividend
            ans += (1 << count)
            n -= (d << count)

        # Handling overflowing condition
        if ans == (1 << 31) and isPositive:
            return 2**31 - 1
        if ans == (1 << 31) and not isPositive:
            return -2**31

        # Returning the quotient
        # with proper sign
        return ans if isPositive else -1 * ans

# TC: O((logN)2).
# SC: O(1).
