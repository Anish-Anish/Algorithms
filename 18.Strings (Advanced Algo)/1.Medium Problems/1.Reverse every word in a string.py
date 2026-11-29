"""
Reverse every word in a string

Given an input string, containing upper-case and lower-case letters, digits, and
spaces( ' ' ). A word is defined as a sequence of non-space characters. The
words in s are separated by at least one space.

Return a string with the words in reverse order, concatenated by a single space.

Example 1:
    Input: s = "welcome to the jungle"
    Output: "jungle the to welcome"
    Explanation: The words in the input string are "welcome", "to", "the", and
        "jungle". Reversing the order of these words gives "jungle", "the",
        "to", and "welcome". The output string should have exactly one space
        between each word.

Example 2:
    Input: s = " amazing coding skills "
    Output: "skills coding amazing"
    Explanation: The input string has leading and trailing spaces, as well as
        multiple spaces between the words "amazing", "coding", and "skills".
        After trimming the leading and trailing spaces and reducing the multiple
        spaces between words to a single space, the words are "amazing",
        "coding", and "skills". Reversing the order of these words gives
        "skills", "coding", and "amazing". The output string should not have any
        leading or trailing spaces and should have exactly one space between
        each word.

Constraints:
    1 <= s.length <= 10^4
    s contains English letters (upper-case and lower-case), digits, and spaces '
        '.
    There is at least one word in s.

Worked example:
    1. Read "one  two three" as three words.
    2. Reverse their order and join with single spaces to get "three two one".

Source:
https://takeuforward.org/practice/dsa/reverse-every-word-in-a-string
"""

# =====================================================
# Brute Force Approach:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForceApproach:
    """
    Steps:
    - First, the string is scanned to extract words, which are sequences of
      non-space characters.
    - These words are stored in a list while ignoring extra spaces.
    - Once all the words are collected, they are concatenated in reverse order
      to form the result.

    Related: Minimum number of bracket reversals to make an expression balanced.
    """

    # Function to reverse every word in the given string
    def reverseWords(self, s: str) -> str:
        n = len(s)  # Length of string

        # List to store the words present in string
        words = []

        # Pointers to mark the start and end of a word
        start = end = 0

        i = 0
        while i < n:

            # Finding the first character of a word (if any)
            while i < n and s[i] == ' ':
                i += 1

            # If no word is found, break
            if i >= n:
                break

            start = i  # Storing the index of first character of word

            # Finding the last character of the word
            while i < n and s[i] != ' ':
                i += 1

            end = i - 1  # Storing the index of last character of word

            # Add the found word to the list of words
            wordFound = s[start:end + 1]
            words.append(wordFound)

        ans = ""

        # Adding all the words to result in the reverse order
        for i in range(len(words) - 1, -1, -1):
            ans += words[i]

            # Adding spaces in between words
            if i != 0:
                ans += ' '

        return ans  # Return the stored result

# TC: O(n).
# SC: O(n).

# =====================================================
# Optimal Approach:
# Approach: Reverse the word order while collapsing excess spaces.
# Pattern: Separate word boundaries from the characters inside each word.


class Solution:
    """
    Steps:
    - Reverse the entire input string first. Start iterating through the string
      to process each word.
    - Words are identified as sequences of characters separated by spaces.
    - For each word found, its characters are reversed individually while
      maintaining their relative positions in the sentence and moving them in
      front to trim down any unnecessary spaces.

    Related: Minimum number of bracket reversals to make an expression balanced.
    """

    def reverseString(self, s, start, end):
        while start < end:
            s[start], s[end] = s[end], s[start]
            start += 1
            end -= 1

    def reverseWords(self, s: str) -> str:
        n = len(s)

        # Reverse the entire string
        s = list(s)
        self.reverseString(s, 0, n - 1)

        i = 0
        j = 0
        start = 0
        end = 0

        while j < n:
            # Skip spaces
            while j < n and s[j] == ' ':
                j += 1
            if j == n:
                break

            start = i

            # Copy the word characters forward
            while j < n and s[j] != ' ':
                s[i] = s[j]
                i += 1
                j += 1

            end = i - 1

            # Reverse the current word using start and end
            self.reverseString(s, start, end)

            # Add a space after the word if it's not the last word
            if j < n:
                s[i] = ' '
                i += 1

        # Remove trailing space if present
        if i > 0 and s[i - 1] == ' ':
            i -= 1

        return "".join(s[:i])

# TC: O(n).
# SC: O(1).
