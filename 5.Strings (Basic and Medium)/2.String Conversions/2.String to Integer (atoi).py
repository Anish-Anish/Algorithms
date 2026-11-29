"""
String to Integer (atoi)

Implement the function myAtoi(s) which converts the given string s to a 32-bit
signed integer (similar to the C/C++ atoi function).

Steps to Implement:

First, ignore any leading whitespace characters ' ' until the first
non-whitespace character is found.
Check the next character to determine the sign. If it’s a '-', the number should
be negative. If it’s a '+', the number should be positive. If neither is found,
assume the number is positive.
Read the digits and convert them into a number. Stop reading once a non-digit
character is encountered or the end of the string is reached. Leading zeros
should be ignored during conversion.
The result should be clamped within the 32-bit signed integer range:
[-2147483648, 2147483647]. If the computed number is outside this range, return
-2147483648 if the number is less than -2147483648, or return 2147483647 if the
number is greater than 2147483647.
Finally, return the computed number after applying all the above steps.

Example 1:
    Input: s = " -12345"
    Output: -12345
    Explanation:
        Ignore leading whitespaces.
        The sign '-' is encountered, indicating the number is negative.
        Digits 12345 are read and converted to -12345.

Example 2:
    Input: s = "4193 with words"
    Output: 4193
    Explanation:
        Read the digits 4193 and stop when encountering the first non-digit
        character (w).

Constraints:
    0 <= s.length <= 200
    s consists of English letters (both lowercase and uppercase), Digits '0' to
        '9', Characters: ' ', '+', '-', and '.'

Worked example:
    1. For s = "   -0042abc", skip the three spaces and record a negative sign.
    2. Read 0, 0, 4, and 2, building the value as previous * 10 + digit.
    3. Stop at "a". Apply the sign and return -42, which fits in 32 bits.

Source: https://takeuforward.org/practice/dsa/string-to-integer-atoi
"""

# =====================================================
# Optimal:
# Approach: Index scan for spaces, sign, then digits with clamping.
# Pattern: A prefix parser stops as soon as the digit run ends.


class Solution:
    """
    Steps:
    - Skip leading spaces and read at most one optional sign.
    - Append digits numerically with value * 10 + digit.
    - Clamp at the signed 32-bit limits or return the signed value.

    Related: Roman to Integer.
    """

    # Method to convert a string to an integer
    def myAtoi(self, input: str) -> int:
        i, n = 0, len(input)

        # Step 1: Skip leading spaces
        while i < n and input[i] == ' ':
            i += 1

        # Step 2: Determine the sign
        sign = 1
        if i < n and input[i] == '-':
            sign = -1
            i += 1
        elif i < n and input[i] == '+':
            i += 1

        # Step 3: Parse digits and calculate result
        result = 0
        while i < n and input[i].isdigit():
            result = result * 10 + (ord(input[i]) - ord('0'))
            i += 1

            # Step 4: Check for overflow
            if result * sign >= 2**31 - 1:
                return 2**31 - 1
            if result * sign <= -2**31:
                return -2**31

        # Step 5: Return the result with sign
        return result * sign

# TC: O(n).
# SC: O(1).
