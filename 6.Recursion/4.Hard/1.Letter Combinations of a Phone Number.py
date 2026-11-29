"""
Letter Combinations of a Phone Number

Given a string consisting of digits from 2 to 9 (inclusive). Return all possible
letter combinations that the number can represent.

Mapping of digits to letters is given in first example.

Example 1:
    Input: digits = "34"
    Output: [ "dg", "dh", "di", "eg", "eh", "ei", "fg", "fh", "fi" ]
    Explanation:
        The 3 is mapped with "def" and 4 is mapped with "ghi".
        So all possible combination by replacing the digits with characters are
        shown in output.

Example 2:
    Input: digits = "3"
    Output: [ "d", "e", "f" ]
    Explanation:
        The 3 is mapped with "def".

Constraints:
    1 <= digits.length <= 4
    digits[i] contains a digit from 2 to 9.

Worked example:
    1. For "23", choose a letter from "abc", then one from "def".
    2. Choosing "a" first gives "ad", "ae", and "af". The three first letters
       give 9 results.

Source:
https://takeuforward.org/practice/dsa/letter-combinations-of-a-phone-number
"""

# =====================================================
# Solution:
# Approach: Keypad map with one recursive level per digit.
# Pattern: Each digit supplies the options for the next position.


class Solution:
    """
    Steps:
    - Map the current digit to its possible letters.
    - Append each option in turn and recurse on the next digit.
    - When all digits are consumed, save the completed string.

    Related: Generate Parentheses.
    """

    def __init__(self):
        # Mapping digits to corresponding characters
        self.map = [
            "", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"
        ]

    # Recursive helper function to generate combinations
    def helper(self, digits, ans, index, current):
        # Base case: if index reaches the end of digits
        if index == len(digits):
            # Add the current combination to the answer
            ans.append(current)
            return
        # Get characters corresponding to the current digit
        s = self.map[int(digits[index])]
        # Loop through the corresponding characters
        for char in s:
            # Recursively call function with next index
            # Add current character to the string
            self.helper(digits, ans, index + 1, current + char)

    # Function to get all letter combinations for a given digit string
    def letterCombinations(self, digits):
        ans = []  # List to store results
        # Return empty list if digits string is empty
        if not digits:
            return ans
        # Initiate recursive function
        self.helper(digits, ans, 0, "")
        return ans  # Return the result

# TC: O(d * 4^d) worst case.
# SC: O(d) recursion depth, plus strings and output.
