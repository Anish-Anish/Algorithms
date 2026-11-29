"""
Surrounded Regions

You are given a matrix mat of size N x M where each cell contains either 'O' or
'X'.

Your task is to replace all 'O' cells that are completely surrounded by 'X' with
'X'.

Rules:

An 'O' (or a group of connected 'O's) is considered surrounded if it is not
connected to any border of the matrix.

Two 'O' cells are considered connected if they are adjacent horizontally or
vertically (not diagonally).

A region of connected 'O's that touches the border (i.e., first row, last row,
first column, or last column) is not surrounded and should not be changed.

Example 1:
    Input: mat = [ ["X", "X", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "O",
        "X"], ["X", "O", "X", "X"] ]
    Diagram:
        +---+---+---+---+
        | X | X | X | X |
        +---+---+---+---+
        | X | O | O | X |
        +---+---+---+---+
        | X | X | O | X |
        +---+---+---+---+
        | X | O | X | X |
        +---+---+---+---+
    Output: [ ["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "X", "X", "X"],
        ["X", "O", "X", "X"] ]
    Explanation:
        The 'O' cells at positions (1,1), (1,2), (2,2), and (3,1) are surrounded
        by 'X' cells in all directions (horizontally and vertically).
        However, the 'O' region at (3,1) is adjacent to an edge of the board, so
        it cannot be completely surrounded by 'X' cells. Therefore, it remains
        unchanged.

Example 2:
    Input: mat = [ ["X", "X", "X"], ["X", "O", "X"], ["X", "X", "X"] ]
    Output: [ ["X", "X", "X"], ["X", "X", "X"], ["X", "X", "X"] ]
    Explanation: The only 'O' cell at position (1,1) is completely surrounded by
        'X' cells in all directions (horizontally and vertically). Hence, it is
        replaced with 'X' in the output.

Constraints:
    N == mat.length
    M == mat[i].length
    1 <= N, M <= 300
    mat[i][j] is 'X' or 'O'.

Worked example:
    1. In a 3 by 3 grid of X with one O in the center, the O has no boundary
       path.
    2. Replace it with X to make the entire grid X.

Source:
https://takeuforward.org/practice/dsa/surrounded-regions
"""

# =====================================================
# Solution:
# Approach: Protect boundary-connected cells before filling interior regions.
# Pattern: A region survives if any of its cells can reach the boundary.


class Solution:
    """
    Steps:
    - Initialize two lists to help navigate through the four possible directions
      (up, right, down, left). Define a function to check if a cell is within
      the matrix boundaries.
    - For the main driver function, traverse the boundaries to find unvisited
      'O' cells and start the DFS traversal from those cells. Mark each cell as
      visited during the traversal.
    - After processing boundary cells, traverse the entire matrix and convert
      all unvisited 'O' cells to 'X' as they are surrounded by 'X'.

    Related: Distance of nearest cell having one.
    """

    def __init__(self):
        # DelRow and delCol for neighbors
        self.delRow = [-1, 0, 1, 0]
        self.delCol = [0, 1, 0, -1]

    # Helper Function to check if a
    # cell is within boundaries
    def isValid(self, i, j, n, m):

        # Return false if cell is invalid
        if i < 0 or i >= n:
            return False
        if j < 0 or j >= m:
            return False

        # Return true if cell is valid
        return True

    # Recursive function to perform DFS
    def dfs(self, row, col, vis, mat, n, m):
        # Mark the node as visited
        vis[row][col] = True

        # Check the 4 neighbors
        for i in range(4):
            # Determine coordinates of new cell
            nRow = row + self.delRow[i]
            nCol = col + self.delCol[i]

            # If an unvisited, valid cell contains 'O'
            if (self.isValid(nRow, nCol, n, m) and
                mat[nRow][nCol] == 'O' and
                not vis[nRow][nCol]):

                # Recursive DFS traversal
                self.dfs(nRow, nCol, vis, mat, n, m)

    # Function to replace surrounded 'O's with 'X's
    def fill(self, mat):
        # Determine the dimensions of matrix
        n = len(mat)
        m = len(mat[0])

        # Visited array
        vis = [[False] * m for _ in range(n)]

        # Traverse the boundaries

        # Traversal for boundary rows
        for j in range(m):
            # Check for unvisited 'O's in boundary rows

            # First row
            if not vis[0][j] and mat[0][j] == 'O':
                # Start DFS traversal from current node
                self.dfs(0, j, vis, mat, n, m)

            # Last row
            if not vis[n - 1][j] and mat[n - 1][j] == 'O':
                # Start DFS traversal from current node
                self.dfs(n - 1, j, vis, mat, n, m)

        # Traversal for boundary columns
        for i in range(n):
            # Check for unvisited 'O's in boundary columns

            # First column
            if not vis[i][0] and mat[i][0] == 'O':
                # Start DFS traversal from current node
                self.dfs(i, 0, vis, mat, n, m)

            # Last column
            if not vis[i][m - 1] and mat[i][m - 1] == 'O':
                # Start DFS traversal from current node
                self.dfs(i, m - 1, vis, mat, n, m)

        # Traverse the matrix and convert
        # the unvisited 'O's into 'X'
        for i in range(n):
            for j in range(m):
                # Check for unvisited 'O's
                if (mat[i][j] == 'O' and
                    not vis[i][j]):

                    mat[i][j] = 'X'

        # Return the updated matrix
        return mat

# TC: O(N*M).
# SC: O(N*M).
