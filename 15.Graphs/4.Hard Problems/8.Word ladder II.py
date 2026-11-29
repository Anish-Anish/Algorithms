"""
Word ladder II

Given two distinct words startWord and targetWord, and a list denoting wordList
of unique words of equal lengths. Find all shortest transformation sequence(s)
from startWord to targetWord. You can return them in any order possible.

In this problem statement, we need to keep the following conditions in mind:

A word can only consist of lowercase characters.

Only one letter can be changed in each transformation.

Each transformed word must exist in the wordList including the targetWord.

startWord may or may not be part of the wordList.

Return an empty list if there is no such transformation sequence.

Example 1:
    Input: startWord = "der", targetWord = "dfs", wordList = ["des", "der",
        "dfr", "dgt", "dfs"]
    Output: [ [ “der”, “dfr”, “dfs” ], [ “der”, “des”, “dfs”] ]
    Explanation: The length of the smallest transformation sequence here is 3.
        Following are the only two shortest ways to get to the targetWord from
        the startWord :
        "der" -> ( replace ‘r’ by ‘s’ ) -> "des" -> ( replace ‘e’ by ‘f’ ) ->
        "dfs".
        "der" -> ( replace ‘e’ by ‘f’ ) -> "dfr" -> ( replace ‘r’ by ‘s’ ) ->
        "dfs".

Example 2:
    Input: startWord = "gedk", targetWord= "geek", wordList = ["geek", "gefk"]
    Output: [ [ “gedk”, “geek” ] ]
    Explanation: The length of the smallest transformation sequence here is 2.
        Following is the only shortest way to get to the targetWord from the
        startWord :
        "gedk" -> ( replace ‘d’ by ‘e’ ) -> "geek".

Constraints:
    N= Number of Words
    M= Length of Word
    1 <= N <= 100
    1 <= M <= 10

Worked example:
    1. From hit to cog, go through hot then dot and dog, or hot then lot and
       log.
    2. Both routes have five words, so both sequences are returned.

Source:
https://takeuforward.org/practice/dsa/word-ladder-ii
"""

from collections import deque

# =====================================================
# Word Ladder (Part 1):
# Approach: Find shortest levels before reconstructing valid word sequences.
# Pattern: Keep every predecessor that reaches a word at its best level.


class SolutionWordLadderPart1:
    """
    Steps:
    - Use a queue for breadth-first search (BFS) to handle sequences of word
      transformations. Add all words from the word list to a set for quick
      lookup. Start with the initial word and add it to the queue.
    - Perform BFS level by level. For each word in the current level.
    - Check if it matches the target word and add the sequence to the results.
      Generate all possible single-letter transformations.

    Related: Word ladder I.
    """

    # Function to determine number of steps
    # to reach from start word to target word
    def findSequences(self, beginWord, endWord, wordList):
        # To store the answer
        ans = []

        # Queue data structure to store
        # the sequence of transformations
        q = deque()

        # Add all the words to a hashset
        st = set(wordList)

        # Add the sequence containing starting word to queue
        q.append([beginWord])

        # Erase starting word from set if it exists
        st.discard(beginWord)

        # Set to store the words that must be deleted
        # after traversal of a level is complete
        toErase = set()

        # Until the queue is empty
        while q:

            # Size of queue
            size = len(q)

            # Traversing all words in current level
            for _ in range(size):

                # Sequence
                seq = q.popleft()

                # Last added word in sequence
                word = seq[-1]

                # If the last word same as end word
                if word == endWord:
                    # Add the sequence to the answer
                    if not ans:
                        ans.append(seq)
                    elif len(ans[-1]) == len(seq):
                        ans.append(seq)

                # Iterate on every character
                for pos in range(len(word)):

                    # Original letter
                    original = word[pos]

                    # Replacing current character with
                    # letters from 'a' to 'z' to match
                    # any possible word from set
                    for ch in 'abcdefghijklmnopqrstuvwxyz':
                        word = word[:pos] + ch + word[pos + 1:]

                        # Check if it exists in the set
                        if word in st:
                            # Update the sequence
                            seq.append(word)

                            # Push in the queue
                            q.append(list(seq))

                            # Add the word to erase map
                            toErase.add(word)

                            # Backtracking step
                            seq.pop()

                    # Update the original letter back
                    word = word[:pos] + original + word[pos + 1:]

            # Erase all the words in set after
            # traversal of a level is completed
            for it in toErase:
                st.discard(it)
            toErase.clear()

            # If answer is found, break
            if ans:
                break

        # Return the result found
        return ans

# TC: O(N*M*26).
# SC: O(N*M).

# =====================================================
# Word Ladder (Part 2):
# Approach: Find shortest levels before reconstructing valid word sequences.
# Pattern: Keep every predecessor that reaches a word at its best level.


class Solution:
    """
    Steps:
    - Create a set containing all words from the provided word list and a queue
      to facilitate BFS traversal. Additionally, use a map to keep track of the
      minimum steps needed to reach each word from the start word.
    - Start from the initial word and perform BFS. For each word, explore all
      possible transformations by changing each character to every letter from
      'a' to 'z'.
    - If a transformed word is found in the word list set, it is added to the
      queue and the map with incremented steps. The word is then removed from
      the set to prevent revisiting.

    Related: Word ladder I.
    """

    def dfs(self, word, beginWord, seq, mpp, ans):
        # If the sequence is complete
        if word == beginWord:

            # Reverse the sequence
            seq.reverse()

            # Store in the result
            ans.append(list(seq))

            # Reverse again for other possible sequences
            seq.reverse()

            # Return
            return

        # Steps to reach the word
        val = mpp[word]

        # Try all possible transformations
        for i in range(len(word)):
            original = word[i]

            for ch in range(ord('a'), ord('z') + 1):
                transformed_word = word[:i] + chr(ch) + word[i + 1:]

                # If a possible transformation is found
                if (transformed_word in mpp and
                    mpp[transformed_word] + 1 == val):

                    # Update the sequence
                    seq.append(transformed_word)

                    # Make recursive DFS call
                    self.dfs(transformed_word, beginWord, seq, mpp, ans)

                    # Pop back for backtracking
                    seq.pop()

            # Restore original word
            word = word[:i] + original + word[i + 1:]

    def findSequences(self, beginWord, endWord, wordList):

        # Length of words
        len_word = len(beginWord)

        # Add all the words to a hashset
        st = set(wordList)

        # Hash map to store the minimum steps needed to reach a word
        mpp = {}

        # Queue for BFS traversal
        q = deque([beginWord])

        # Erasing the initial word from the set if it exists
        if beginWord in st:
            st.remove(beginWord)

        # Step count
        steps = 1

        # Storing the initial pair in map
        mpp[beginWord] = steps

        # Until the queue is empty
        while q:

            # Get the word and steps
            word = q.popleft()
            steps = mpp[word]

            # Check for every possible transformation
            for i in range(len_word):
                original = word[i]

                for ch in range(ord('a'), ord('z') + 1):
                    transformed_word = word[:i] + chr(ch) + word[i + 1:]

                    # If a possible transformation is found
                    if transformed_word in st:

                        # Store it in map
                        mpp[transformed_word] = steps + 1

                        # Push in the queue
                        q.append(transformed_word)

                        # Erase word from list
                        st.remove(transformed_word)

                # Restore original word
                word = word[:i] + original + word[i + 1:]

        # Return an empty list if reaching
        # the target word is not possible
        if endWord not in mpp:
            return []

        # To store the answer
        ans = []

        # To store the possible sequence of transformations
        seq = [endWord]

        # Backtracking step
        self.dfs(endWord, beginWord, seq, mpp, ans)

        # Return the computed result
        return ans

# TC: O(N*M).
# SC: O(N2*M).
