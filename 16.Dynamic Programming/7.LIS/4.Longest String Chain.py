"""
Longest String Chain

You are given an array of words where each word consists of lowercase English
letters.

word_A is a predecessor of word_B if and only if we can insert exactly one
letter anywhere in word_A without changing the order of the other characters to
make it equal to word_B.

For example, "abc" is a predecessor of "abac", while "cba" is not a predecessor
of "bcad".

A word chain is a sequence of words [word_1, word_2, ..., word_k] with k >= 1,
where word_1 is a predecessor of word_2, word_2 is a predecessor of word_3, and
so on. A single word is trivially a word chain with k == 1.

Return the length of the longest possible word chain with words chosen from the
given list of words.

Example 1:
    Input: words = ["a", "ab", "abc", "abcd", "abcde"]
    Output: 5
    Explanation: The longest chain is ["a", "ab", "abc", "abcd", "abcde"].
        Each word in the chain is formed by adding exactly one character to the
        previous word.

Example 2:
    Input: words = ["dog", "dogs", "dots", "dot", "d", "do"]
    Output: 4
    Explanation: The longest chain is ["d", "do", "dot", "dots"].
        Each word is formed by inserting one character into the previous word.

Constraints:
    1 <= words.length <= 1000
    1 <= words[i].length <= 25
    words[i] only consists of lowercase English letters.

Worked example:
    1. With ["a", "ab", "abc"], each word extends the previous one by a letter.
    2. The longest chain has three words.

Source:
https://takeuforward.org/practice/dsa/longest-string-chain
"""

# =====================================================
# Solution:
# Approach: Process shorter words before longer words and test predecessors.
# Pattern: Removing one letter from the longer word generates all candidates.


class Solution:
    """
    Steps:
    - Sort the words by their length in ascending order to ensure that when
      processing a word, all possible shorter predecessors have already been
      considered.
    - For each word, find all possible predecessors by removing one character at
      a time.
    - Check if the predecessor exists among the processed words.

    Related: Largest Divisible Subset.
    """

    # Function to return the length of the longest string chain possible
    def longestStrChain(self, words):
        n = len(words)  # Size of the array
        words.sort(key=len)
        dp = [1] * n  # DP array

        # To store the length of longest string chain
        maxLen = 0

        # Computing the DP array
        for i in range(n):

            # For each previous index
            for j in range(i):

                # If the element at index i can be
                # included in the chain ending at index j
                if self.checkPossible(words[i], words[j]) and dp[i] < dp[j] + 1:
                    dp[i] = dp[j] + 1  # Update the DP value

            # If a longer chain is found, update the values
            if dp[i] > maxLen:
                maxLen = dp[i]

        return maxLen

    # Function to check if the string can be added to the chain
    def checkPossible(self, s, t):
        # Base case
        if len(s) != len(t) + 1:
            return False

        i, j = 0, 0  # Pointers

        # Traverse until the first string is exhausted
        while i < len(s):

            # Move both pointers if characters matches
            if j < len(t) and s[i] == t[j]:
                i += 1
                j += 1
            # Otherwise
            else:
                i += 1

        # Return true if both the string gets exhausted
        if i == len(s) and j == len(t):
            return True
        return False  # Return false otherwise

# TC: O(N2 × L).
# SC: O(N).
