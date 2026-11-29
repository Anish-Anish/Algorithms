"""
Trie Implementation and Operations

Implement the Trie class:

Trie(): Initializes the trie object.

void insert (String word): Inserts the string word into the trie.

boolean search (String word): Returns true if the string word is in the trie
(i.e., was inserted before), and false otherwise.

boolean startsWith (String prefix): Returns true if there is a previously
inserted string word that has the prefix prefix, and false otherwise.

Example 1:
    Input: ["Trie", "insert", "search", "search", "startsWith", "insert",
        "search"]
        [ [] , "apple", "apple", "app", "app", "app", "app" ]
    Output: [null, null, true, false, true, null, true]
    Explanation:
        Trie trie = new Trie()
        trie.insert("apple")
        trie.search("apple") // return True
        trie.search("app") // return False
        trie.startsWith("app") // return True
        trie.insert("app")
        trie.search("app") // return True

Example 2:
    Input: ["Trie" , "insert" , "insert" , "startsWith" , "search" ]
        [ [] , "takeu" , "banana" , "bana" , "takeu" ]
    Output: [null, null, null, true, true]
    Explanation:
        Trie trie = new Trie()
        trie.insert("takeu")
        trie.insert("banana")
        trie.startsWith("bana") // return True
        trie.search("takeu") // return True

Constraints:
    1 <= word.length , prefix.length <= 2000
    word and prefix consist only of lowercase English letters.
    At most 3*10^4 calls in total will be made to insert, search and startsWith.

Worked example:
    1. Insert "cat", creating c -> a -> t and marking t as a word end.
    2. Searching for "ca" fails, while checking the prefix "ca" succeeds.

Source:
https://takeuforward.org/practice/dsa/trie-implementation-and-operations
"""

class Node:
    # Array to store links to child nodes,
    # each index represents a letter
    def __init__(self):
        self.links = [None] * 26

        # Flag indicating if
        # the node marks the end
        # of a word
        self.flag = False

    # Check if the node contains
    # a specific key (letter)
    def containsKey(self, ch):
        return self.links[ord(ch) - ord('a')] is not None

    # Insert a new node with a specific
    # key (letter) into the Trie
    def put(self, ch, node):
        self.links[ord(ch) - ord('a')] = node

    # Get the node with a specific
    # key (letter) from the Trie
    def get(self, ch):
        return self.links[ord(ch) - ord('a')]

    # Set the current node
    # as the end of a word
    def setEnd(self):
        self.flag = True

    # Check if the
    # current node marks
    # the end of a word
    def isEnd(self):
        return self.flag

# =====================================================
# Solution:
# Approach: Walk or create one trie edge per character.
# Pattern: Shared prefixes share the same links; an end marker distinguishes.


class Trie:
    """
    Steps:
    - Walk or create one trie edge per character.
    - Shared prefixes share the same links; an end marker distinguishes words.

    Related: Trie Implementation and Advanced Operations.
    """

    # Constructor to
    # initialize the
    # Trie with an
    # empty root node
    def __init__(self):
        self.root = Node()

    # Inserts a word into the Trie
    # Time Complexity O(len), where len
    # is the length of the word
    def insert(self, word):
        node = self.root
        for ch in word:
            if not node.containsKey(ch):
                # Create a new node for
                # the letter if not present
                node.put(ch, Node())
            # Move to the next node
            node = node.get(ch)
        # Mark the end of the word
        node.setEnd()

    # Returns if the word
    # is in the trie
    def search(self, word):
        node = self.root
        for ch in word:
            if not node.containsKey(ch):
                # If a letter is
                # not found, the word
                # is not in the Trie
                return False
            # Move to the next node
            node = node.get(ch)
        # Check if the last node
        # marks the end of a word
        return node.isEnd()

    # Returns if there is any word in the
    # trie that starts with the given prefix
    def startsWith(self, prefix):
        node = self.root
        for ch in prefix:
            if not node.containsKey(ch):
                # If a letter is not
                # found, there is
                # no word with the
                # given prefix
                return False
            # Move to the next node
            node = node.get(ch)
        # Prefix Found
        return True

# SC: O(N).
