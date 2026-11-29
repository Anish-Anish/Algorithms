"""
Trie Implementation and Advanced Operations

Implement "TRIE” data structure from scratch with the following functions.

Trie(): Initialize the object of this “TRIE” data structure.

insert(“WORD”): Insert the string “WORD” into this “TRIE” data structure.

countWordsEqualTo(“WORD”): Return how many times this “WORD” is present in this
“TRIE”.

countWordsStartingWith(“PREFIX”): Return how many words are there in this “TRIE”
that have the string “PREFIX” as a prefix.

erase(“WORD”): Delete one occurrence of the string “WORD” from the “TRIE”.

Example 1:
    Input: ["Trie", "insert", "countWordsEqualTo", "insert",
        "countWordsStartingWith", "erase", "countWordsStartingWith"]
        [ "apple", "apple", "app", "app", "apple", "app" ]
    Output: [null, null, 1, null, 2, null, 1]
    Explanation:
        Trie trie = new Trie()
        trie.insert("apple")
        trie.countWordsEqualTo("apple") // return 1
        trie.insert("app")
        trie.countWordsStartingWith("app") // return 2
        trie.erase("apple")
        trie.countWordsStartingWith("app") // return 1

Example 2:
    Input: ["Trie", "insert", "countWordsEqualTo", "insert", "erase",
        "countWordsStartingWith"]
        [ "mango", "apple", "app", "app", "mango" ]
    Output: [null, null, 0, null, null, 1]
    Explanation:
        Trie trie = new Trie()
        trie.insert("mango")
        trie.countWordsEqualTo("apple") // return 0
        trie.insert("app")
        trie.erase("app")
        trie.countWordsStartingWith("mango") // return 1

Constraints:
    1 <= word.length , prefix.length <= 2000
    word and prefix consist only of lowercase English letters.
    At most 3*10^4 calls in total will be made to insert, countWordsEqualTo ,
        countWordsStartingWith and erase.

Worked example:
    1. Insert "cat" twice and "car" once. The count for prefix "ca" is 3.
    2. Erase one "cat". Its exact count becomes 1 and the prefix count becomes
       2.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Tries / Theory
"""

class Node:
    def __init__(self):
        # Array to store links to child nodes,
        # each index represents a letter
        self.links = [None] * 26
        # Counter for number of words
        # that end at this node
        self.cntEndWith = 0
        # Counter for number of words
        # that have this node as a prefix
        self.cntPrefix = 0

    # Check if the node contains
    # a specific key (letter)
    def containsKey(self, ch):
        # Check if the link corresponding
        # to the character exists
        return self.links[ord(ch) - ord('a')] is not None

    # Get the node with a specific
    # key (letter) from the Trie
    def get(self, ch):
        # Return the link
        # corresponding to the character
        return self.links[ord(ch) - ord('a')]

    # Insert a new node with a specific
    # key (letter) into the Trie
    def put(self, ch, node):
        # Set the link corresponding to
        # the character to the provided node
        self.links[ord(ch) - ord('a')] = node

    # Increment the count of words
    # that end at this node
    def increaseEnd(self):
        # Increment the counter
        self.cntEndWith += 1

    # Increment the count of words
    # that have this node as a prefix
    def increasePrefix(self):
        # Increment the counter
        self.cntPrefix += 1

    # Decrement the count of words
    # that end at this node
    def deleteEnd(self):
        # Decrement the counter
        self.cntEndWith -= 1

    # Decrement the count of words
    # that have this node as a prefix
    def reducePrefix(self):
        # Decrement the counter
        self.cntPrefix -= 1

# =====================================================
# Solution:
# Approach: Store word-ending and prefix frequencies at trie nodes.
# Pattern: Counters preserve multiplicity when the same key is inserted again.


class Trie:
    """
    Steps:
    - Store word-ending and prefix frequencies at trie nodes.
    - Counters preserve multiplicity when the same key is inserted again.

    Related: Trie Implementation and Operations.
    """

    def __init__(self):
        # Constructor to initialize the
        # Trie with an empty root node
        self.root = Node()

    # Inserts a word into the Trie
    # Time Complexity O(len), where len
    # is the length of the word
    def insert(self, word):
        # Start from the root node
        node = self.root
        # Iterate over each
        # character in the word
        for ch in word:
            if not node.containsKey(ch):
                # Create a new node
                # for the character
                node.put(ch, Node())
            # Move to the child node
            # corresponding to the character
            node = node.get(ch)
            # Increment the prefix
            # count for the node
            node.increasePrefix()
        # Increment the end count
        # for the last node of the word
        node.increaseEnd()

    # Returns the number of words
    # equal to a given word
    def countWordsEqualTo(self, word):
        # Start from the root node
        node = self.root
        # Iterate over each character in the word
        for ch in word:
            if node.containsKey(ch):
                # Move to the child node
                # corresponding to the character
                node = node.get(ch)
            else:
                # Return 0 if the
                # character is not found
                return 0
        # Return the count of
        # words ending at the node
        return node.cntEndWith

    # Returns the number of words
    # starting with a given prefix
    def countWordsStartingWith(self, word):
        # Start from the root node
        node = self.root
        # Iterate over each character in the prefix
        for ch in word:
            if node.containsKey(ch):
                # Move to the child node
                # corresponding to the character
                node = node.get(ch)
            else:
                # Return 0 if the
                # character is not found
                return 0
        # Return the count of
        # words with the prefix
        return node.cntPrefix

    # Erases a word from the Trie
    def erase(self, word):
        # Check if the word exists
        # before trying to erase
        if self.countWordsEqualTo(word) == 0:
            return

        # Start from the root node
        node = self.root
        # Iterate over each character in the word
        for ch in word:
            if node.containsKey(ch):
                # Move to the child node
                # corresponding to the character
                node = node.get(ch)
                # Decrement the prefix
                # count for the node
                node.reducePrefix()
            else:
                # Return if the
                # character is not found
                return
        # Decrement the end count
        # for the last node of the word
        node.deleteEnd()

# TC: O(N).
# SC: O(N).
