"""
Number of enclaves

Given an N x M binary matrix grid, where 0 represents a sea cell and 1
represents a land cell. A move consists of walking from one land cell to another
adjacent (4-directionally) land cell or walking off the boundary of the grid.
Find the number of land cells in the grid for which we cannot walk off the
boundary of the grid in any number of moves.

Example 1:
    Input: grid = [[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
    Diagram:
        +---+---+---+---+
        | 0 | 0 | 0 | 0 |
        +---+---+---+---+
        | 1 | 0 | 1 | 0 |
        +---+---+---+---+
        | 0 | 1 | 1 | 0 |
        +---+---+---+---+
        | 0 | 0 | 0 | 0 |
        +---+---+---+---+
    Output: 3
    Explanation:
        The highlighted cells represents the land cells.

Example 2:
    Input: grid = [[0, 0, 0, 1],[0, 0, 0, 1], [0, 1, 1, 0], [0, 0, 1, 0], [0, 0,
        0, 0]]
    Diagram:
        +---+---+---+---+
        | 0 | 0 | 0 | 1 |
        +---+---+---+---+
        | 0 | 0 | 0 | 1 |
        +---+---+---+---+
        | 0 | 1 | 1 | 0 |
        +---+---+---+---+
        | 0 | 0 | 1 | 0 |
        +---+---+---+---+
        | 0 | 0 | 0 | 0 |
        +---+---+---+---+
    Output: 3
    Explanation:
        The highlighted cells represents the land cells.

Constraints:
    1 <= N, M <= 500
    grid[i][j] == 0 or 1

Worked example:
    1. Place one land cell in the center of a 3 by 3 water grid.
    2. No boundary land reaches it, so there is one enclave cell.

Source:
https://takeuforward.org/practice/dsa/number-of-enclaves
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Mark land reachable from the boundary, then count the rest.
# Pattern: Boundary reachability distinguishes escaping land from enclaves.


class Solution:
    """
    Steps:
    - Set up arrays to represent movements in four directions (up, right, down,
      left). Create a helper function to check if a given cell is within the
      grid boundaries.
    - Implement a BFS function to traverse the grid from a given starting cell,
      marking all connected land cells.
    - Use a queue to facilitate BFS traversal. Create a visited array to keep
      track of which cells have been processed.

    Related: Flood fill algorithm.
    """

    def __init__(self):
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

    # Function to perform BFS traversal
    def bfs(self, grid, q, vis):

        # Getting the dimensions of image
        n = len(grid)
        m = len(grid[0])

        # Until the queue is empty
        while q:
            # Get the cell from queue
            cell = q.popleft()

            # Get its coordinates
            row, col = cell

            # Traverse its 4 neighbors
            for i in range(4):

                # Coordinates of new cell
                nRow = row + self.delRow[i]
                nCol = col + self.delCol[i]

                # check for valid, unvisited
                # and land cells
                if (self.isValid(nRow, nCol, n, m) and
                    grid[nRow][nCol] == 1 and
                    vis[nRow][nCol] == False):

                    # Mark the new cell as visited
                    # and add it to the queue
                    vis[nRow][nCol] = True
                    q.append((nRow, nCol))

    # Function to find number of enclaves
    def numberOfEnclaves(self, grid):

        # Get the dimensions of grid
        n = len(grid)
        m = len(grid[0])

        # Queue for BFS traversal
        q = deque()

        # Visited array
        vis = [[False] * m for _ in range(n)]

        # Traverse the grid and add
        # the border land cells to queue
        for i in range(n):
            for j in range(m):

                # If the land cell is at
                # border, add it to queue
                if ((i == 0 or i == n-1 or
                     j == 0 or j == m-1) and
                    grid[i][j] == 1):

                    vis[i][j] = True
                    q.append((i, j))

        # Perform the bfs traversal
        # from border land cells
        self.bfs(grid, q, vis)

        # Count to store number of enclaves
        count = 0

        # Traverse the grid
        for i in range(n):
            for j in range(m):

                # If cell is a land cell and
                # unvisited, update the count
                if grid[i][j] == 1 and not vis[i][j]:
                    count += 1

        # Return count as answer
        return count

# TC: O(N*M).
# SC: O(N*M).
