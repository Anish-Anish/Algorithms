"""
Word ladder I

Given are the two distinct words startWord and targetWord, and a list of size N,
denoting wordList of unique words of equal size M. Find the length of the
shortest transformation sequence from startWord to targetWord.

Keep the following conditions in mind:

A word can only consist of lowercase characters.

Only one letter can be changed in each transformation.

Each transformed word must exist in the wordList including the targetWord.

startWord may or may not be part of the wordList

Note: If there’s no possible way to transform the sequence from startWord to
targetWord return 0.

Example 1:
    Input: wordList = ["des","der","dfr","dgt","dfs"], startWord = "der",
        targetWord = "dfs"
    Output: 3
    Explanation:
        The length of the smallest transformation sequence from "der" to "dfs"
        is 3
        i.e. "der" -> (replace ‘e’ by ‘f’) -> "dfr" -> (replace ‘r’ by ‘s’) ->
        "dfs".
        So, it takes 3 different strings for us to reach the targetWord. Each of
        these strings are present in the wordList.

Example 2:
    Input: wordList = ["geek", "gefk"], startWord = "gedk", targetWord= "geek"
    Output: 2
    Explanation:
        The length of the smallest transformation sequence from "gedk" to "geek"
        is 2
        i.e. "gedk" -> (replace ‘d’ by ‘e’) -> "geek" .
        So, it takes 2 different strings for us to reach the targetWord. Each of
        these strings are present in the wordList.

Constraints:
    1 <= wordList.length <= 100
    1 <= wordList[i].length <= 10
    startWord.length == targetWord.length == wordList[i].length
    startWord, targetWord, and wordList[i] consist of lowercase English letters.
    startWord!= targetWord

Worked example:
    1. With dictionary hot, dot, dog, cog, start at hit.
    2. Follow hit -> hot -> dot -> dog -> cog. The sequence length is 5.

Source:
https://takeuforward.org/practice/dsa/word-ladder-i
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Run BFS over valid one-letter word changes.
# Pattern: Each edge changes one letter, so the first target level is shortest.


class Solution:
    """
    Steps:
    - Use a queue to store pairs of words and their corresponding transformation
      steps. Start with the initial word and step count of 1.
    - Convert the word list into a hash set for efficient word existence checks
      and removal operations.
    - While the queue is not empty.

    Related: Shortest path in undirected graph with unit weights.
    """

    # Function to determine number of steps
    # to reach from start ward to target word
    def wordLadderLength(self, startWord,
                        targetWord, wordList):

        # Queue data structure to store pair:
        # {"word", steps to reach "word"}
        q = deque([(startWord, 1)])

        # Add all the words to a hashset
        st = set(wordList)

        # If target word is not there in word list,
        # return 0 as it is not possible to transform
        if targetWord not in st:
            return 0

        # Erase the starting word
        # from set (if it exists)
        st.discard(startWord)

        # Until the queue is empty
        while q:

            # Get the word from queue
            word, steps = q.popleft()

            # Return steps if target word is achieved
            if word == targetWord:
                return steps

            # Iterate on every character
            for i in range(len(word)):
                # Store the original letter
                original = word[i]

                # Replacing current character with
                # letters from 'a' to 'z' to match
                # any possible word from set
                for ch in range(ord('a'), ord('z') + 1):
                    word = word[:i] + chr(ch) + word[i+1:]

                    # Check if it exists in the set
                    if word in st:

                        # Erase the word from set
                        st.remove(word)

                        # Add the transition to the queue
                        q.append((word, steps + 1))

                # Update the original letter back
                word = word[:i] + original + word[i+1:]

        # If no transformation sequence
        # is found, return 0
        return 0

# TC: O(N*M*26).
# SC: O(N).
