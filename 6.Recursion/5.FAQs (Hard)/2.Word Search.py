"""
Word Search

Given a grid of n x m dimension grid of characters board and a string word. The
word can be created by assembling the letters of successively surrounding cells,
whether they are next to each other vertically or horizontally. It is forbidden
to use the same letter cell more than once.

Return true if the word exists in the grid otherwise false.

Example 1:
    Input: board = [ ["A", "B", "C", "E"] , ["S" ,"F" ,"C" ,"S"] , ["A", "D",
        "E", "E"] ] , word = "ABCCED"
    Output: true
    Explanation:
        The word is coloured in yellow.

Example 2:
    Input: board = [["A", "B", "C", "E"] , ["S", "F", "C", "S"] , ["A", "D",
        "E", "E"]] , word = "SEE"
    Output: true
    Explanation:
        The word is coloured in yellow.

Constraints:
    n = board.length
    m = board[i].length
    1 <= n, m <= 6
    1 <= word.length <= 15
    board and word consist of only lowercase and uppercase English letters.

Worked example:
    1. Consider rows ["A", "B"] and ["D", "C"] with the word "ABC".
    2. Start at A, move right to B, then down to C. No cell is reused.

Source: https://takeuforward.org/practice/dsa/word-search
"""

# =====================================================
# Solution:
# Approach: Grid DFS with temporary visited marking and restoration.
# Pattern: A path that cannot reuse cells needs per-branch visited state.


class Solution:
    """
    Steps:
    - Start at each cell and compare against the next letter.
    - Mark a matching cell, recurse on four neighbors, then restore it.
    - Return true if a branch matches the entire word.

    Related: Rat in a Maze.
    """

    # Helper function to check if the word exists starting from cell (i, j)
    def func(self, board, i, j, word, k):
        # If all characters of the word are found
        if k == len(word):
            return True
        # Boundary conditions and character mismatch check
        if (
            i < 0 or j < 0 or i >= len(board) or j >= len(board[0])
            or word[k] != board[i][j]
        ):
            return False

        # Temporarily mark the cell as visited
        temp = board[i][j]
        board[i][j] = ' '

        # Check all four possible directions (down, up, right, left)
        ans = (self.func(board, i + 1, j, word, k + 1) or
               self.func(board, i - 1, j, word, k + 1) or
               self.func(board, i, j + 1, word, k + 1) or
               self.func(board, i, j - 1, word, k + 1))

        # Restore the original character in the cell
        board[i][j] = temp

        return ans

    # Main function to check if the word exists in the board
    def exist(self, board, word):
        # Iterate through each cell in the board
        for i in range(len(board)):
            for j in range(len(board[0])):
                # If the first character matches, start the search
                if board[i][j] == word[0]:
                    # If the word is found, return true
                    if self.func(board, i, j, word, 0):
                        return True
        # If the word is not found, return False
        return False

# TC: O(rows * cols * 3^L) worst case.
# SC: O(L) stack.
