"""
Number of islands

Given a grid of size N x M (N is the number of rows and M is the number of
columns in the grid) consisting of '0's (Water) and ‘1's(Land). Find the number
of islands.

An island is surrounded by water and is formed by connecting adjacent lands
horizontally or vertically or diagonally i.e., in all 8 directions.

Example 1:
    Input: grid = [ ["1", "1", "1", "0", "1"], ["1", "0", "0", "0", "0"], ["1",
        "1", "1", "0", "1"], ["0", "0", "0", "1", "1"] ]
    Diagram:
        +---+---+---+---+---+
        | 1 | 1 | 1 | 0 | 1 |
        +---+---+---+---+---+
        | 1 | 0 | 0 | 0 | 0 |
        +---+---+---+---+---+
        | 1 | 1 | 1 | 0 | 1 |
        +---+---+---+---+---+
        | 0 | 0 | 0 | 1 | 1 |
        +---+---+---+---+---+
    Output: 2
    Explanation: This grid contains 2 islands. Each '1' represents a piece of
        land, and the islands are formed by connecting adjacent lands
        horizontally or vertically. Despite some islands having a common edge,
        they are considered separate islands because there is no land
        connectivity in any of the eight directions between them. Therefore, the
        grid contains 2 islands.

Example 2:
    Input: grid = [ ["1", "0", "0", "0", "1"], ["0", "1", "0", "1", "0"], ["0",
        "0", "1", "0", "0"], ["0", "1", "0", "1"," 0"] ]
    Output: 1
    Explanation: In the given grid, there's only one island as all the '1's are
        connected either horizontally, vertically, or diagonally, forming a
        single contiguous landmass surrounded by water on all sides.

Constraints:
    · N == grid.length
    · M == grid[i].length
    · 1 <= N, M <= 300
    · grid[i][j] is '0' or '1'.

Worked example:
    1. Put land at opposite corners of a 3 by 3 all-water grid.
    2. The two cells are separated by water, so they count as two islands.

Source:
https://takeuforward.org/practice/dsa/number-of-islands
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Traverse and mark each connected land region.
# Pattern: A new search starts only when encountering unseen land.


class Solution:
    """
    Steps:
    - Determine the dimensions of grid. Create a 2D visited array and initialize
      all values as false. Initialize a counter for the number of islands.
    - Loop through each cell in the grid. If the cell is land and not yet
      visited, it signifies the start of a new island.
    - Use BFS to explore all connected land cells starting from this cell and
      mark them visited.Increase the island count after completing the BFS for
      the current island.

    Related: Number of provinces.
    """

    # Function to determine if the cell is
    # valid (within grid's boundaries)
    def isValid(self, i, j, n, m):
        if i < 0 or i >= n:
            return False
        if j < 0 or j >= m:
            return False

        # Return true if cell is valid
        return True

    def bfs(self, i, j, vis, grid):
        # mark it visited
        vis[i][j] = True

        # Queue required for BFS traversal
        q = deque()

        # push the node in queue
        q.append((i, j))

        # Dimensions of grid
        n = len(grid)
        m = len(grid[0])

        # Until the queue becomes empty
        while q:
            # Get the cell from queue
            row, col = q.popleft()

            # Traverse the 8 neighbours
            for delRow in range(-1, 2):
                for delCol in range(-1, 2):
                    # Coordinates of new cell
                    newRow = row + delRow
                    newCol = col + delCol

                    # Check if the new cell is valid,
                    # unvisited, and a land cell
                    if (
                        self.isValid(newRow, newCol, n, m) and
                        grid[newRow][newCol] == '1' and
                        not vis[newRow][newCol]
                    ):
                        # Mark the node as visited
                        vis[newRow][newCol] = True

                        # Push new cell in queue
                        q.append((newRow, newCol))

    # Function to find the number of islands in given grid
    def numIslands(self, grid):
        # Size of the grid
        n = len(grid)
        m = len(grid[0])

        # Visited array
        vis = [[False for _ in range(m)] for _ in range(n)]

        # To store the count of islands
        count = 0

        # Traverse the grid
        for i in range(n):
            for j in range(m):
                # If not visited and is a land,
                # start a new traversal
                if not vis[i][j] and grid[i][j] == '1':
                    count += 1
                    self.bfs(i, j, vis, grid)

        return count

# TC: O(N*M).
# SC: O(N*M).
