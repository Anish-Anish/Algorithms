"""
Roman to Integer

Roman numerals are represented by seven different symbols:

    I = 1
    V = 5
    X = 10
    L = 50
    C = 100
    D = 500
    M = 1000

Roman numerals are typically written from largest to smallest, left to right.
However, in specific cases, a smaller numeral placed before a larger one
indicates subtraction.

The following subtractive combinations are valid:

    I before V (5) and X (10) → 4 and 9
    X before L (50) and C (100) → 40 and 90
    C before D (500) and M (1000) → 400 and 900

Given a Roman numeral, convert it to an integer.

Example 1:
    Input: s = "III"
    Output: 3
    Explanation:
        III = 1 + 1 + 1 = 3

Example 2:
    Input: s = "XLII"
    Output: 42
    Explanation:
        XL = 40, II = 2 → 40 + 2 = 42

Constraints:
    1 <= s.length <= 15
    s contains only the characters ('I', 'V', 'X', 'L', 'C', 'D', 'M')
    It is guaranteed that s is a valid Roman numeral in the range [1, 3999]

Worked example:
    1. Read "MCMXCIV". Add 1000 for the first M.
    2. C before M means -100 + 1000; X before C means -10 + 100.
    3. I before V means -1 + 5. The total is 1994.

Source: https://takeuforward.org/practice/dsa/roman-to-integer
"""

# =====================================================
# Solution:
# Approach: Symbol-value map + one-character lookahead.
# Pattern: On valid input, a smaller symbol before a larger one is subtractive.


class Solution:
    """
    Steps:
    - Look up the value of each Roman symbol.
    - Subtract it if the next symbol is larger. Otherwise add it.

    Related: String to Integer (atoi).
    """

    # Function to convert roman numeral into an integer
    def romanToInt(self, s: str) -> int:
        # Mapping Roman symbols to their integer values
        mp = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}

        # Result variable
        total = 0

        # Traverse the string
        for i in range(len(s)):
            # If next value is larger, subtract current value
            if i + 1 < len(s) and mp[s[i]] < mp[s[i + 1]]:
                total -= mp[s[i]]
            # Otherwise add current value
            else:
                total += mp[s[i]]
        return total

# TC: O(n).
# SC: O(1) for the seven-symbol map.
