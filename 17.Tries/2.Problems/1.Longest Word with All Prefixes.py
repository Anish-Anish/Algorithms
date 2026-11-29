"""
Longest Word with All Prefixes

Given a string array nums of length n. A string is called a complete string if
every prefix of this string is also present in the array nums.

Find the longest complete string in the array nums.

If there are multiple strings with the same length, return the lexicographically
smallest one and if no string exists, return "None" (without quotes).

Example 1:
    Input: nums = [ "n", "ni", "nin", "ninj" , "ninja" , "nil" ]
    Output: ninja
    Explanation:
        The word "ninja" is the longest word which has all its prefixes present
        in the array.

Example 2:
    Input: nums = [ "ninja" , "night" , "nil" ]
    Output: None
    Explanation:
        There is no string that has all its prefix present in array. So we
        return None.

Constraints:
    1 <= n <= 10^5
    1 <= nums[i].length <= 10^5
    1 <= sum(nums[i].length) <= 10^5
    nums[i] consist only of lowercase English characters

Worked example:
    1. Insert ["a", "ap", "app", "apple"].
    2. "apple" fails because "appl" is missing. The longest complete word is
       "app".

Source:
https://takeuforward.org/practice/dsa/longest-word-with-all-prefixes
"""

class Node:
    def __init__(self):
        # To store references to child nodes
        self.links = [None] * 26
        # Flag to indicate end of a word
        self.flag = False

    # Checks if the current character link exists
    def containsKey(self, ch):
        return self.links[ord(ch) - ord('a')] is not None

    # Returns the next node corresponding to the character
    def get(self, ch):
        return self.links[ord(ch) - ord('a')]

    # Creates a link to the next node for the current character
    def put(self, ch, node):
        self.links[ord(ch) - ord('a')] = node

    # Marks the end of a word
    def setEnd(self):
        self.flag = True

    # Checks if the current node is the end of a word
    def isEnd(self):
        return self.flag

class Trie:
    def __init__(self):
        # Root node of the Trie
        self.root = Node()

    # Inserts a word into the Trie
    def insert(self, word):
        node = self.root
        for char in word:
            if not node.containsKey(char):
                node.put(char, Node())
            node = node.get(char)
        # Marks the end of the inserted word
        node.setEnd()

    # Checks if all prefixes of the given word exist in the Trie
    def checkIfAllPrefixExists(self, word):
        node = self.root
        for char in word:
            if node.containsKey(char):
                node = node.get(char)
                if not node.isEnd():
                    # Prefix is incomplete, return false
                    return False
            else:
                # Return false if a character link is missing
                return False
        # All prefixes exist
        return True

# =====================================================
# Solution:
# Approach: Check that every node along a candidate word ends a word.
# Pattern: A complete prefix chain requires an end marker at every step.


class Solution:
    """
    Steps:
    - Iterate through each word in the input list and insert it into the Trie.
    - Initialize an empty string to represent the longest complete string found
      so far.
    - Iterate through each word in the input list again and check if all its
      prefixes are present in the Trie.

    Related: Number of distinct substrings in a string.
    """

    def completeString(self, nums):
        # Create a new Trie
        trie = Trie()

        # Insert all words into the Trie
        for word in nums:
            trie.insert(word)

        longest = ""  # Stores the longest valid word

        # Check each word to find the longest one where all prefixes exist
        for word in nums:
            if trie.checkIfAllPrefixExists(word):
                if len(word) > len(longest):
                    longest = word
                elif len(word) == len(longest) and word < longest:
                    longest = word  # Lexicographically smaller word

        # Return result or "None"
        return longest if longest else "None"

# TC: O(N*M).
# SC: O(N).
