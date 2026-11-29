"""
Number of distinct islands

You are given a 2D matrix grid of size N × M, where each cell contains either 0
or 1. Find the number of distinct islands where a group of connected 1s
(horizontally or vertically) forms an island. Two islands are considered to be
same if and only if one island is equal to another (not rotated or reflected).

Example 1:
    Input: grid = [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 0, 1, 1],[0, 0, 0,
        1, 1]]
    Diagram:
        +---+---+---+---+---+
        | 1 | 1 | 0 | 0 | 0 |
        +---+---+---+---+---+
        | 1 | 1 | 0 | 0 | 0 |
        +---+---+---+---+---+
        | 0 | 0 | 0 | 1 | 1 |
        +---+---+---+---+---+
        | 0 | 0 | 0 | 1 | 1 |
        +---+---+---+---+---+
    Output: 1
    Explanation:
        Same colored islands are equal. We have 2 equal islands, so we have only
        1 distinct island.

Example 2:
    Input: grid = [[1, 1, 0, 1, 1], [1, 0, 0, 0, 0], [0, 0, 0, 0, 1],[1, 1, 0,
        1, 1]]
    Diagram:
        +---+---+---+---+---+
        | 1 | 1 | 0 | 1 | 1 |
        +---+---+---+---+---+
        | 1 | 0 | 0 | 0 | 0 |
        +---+---+---+---+---+
        | 0 | 0 | 0 | 0 | 1 |
        +---+---+---+---+---+
        | 1 | 1 | 0 | 1 | 1 |
        +---+---+---+---+---+
    Output: 3
    Explanation:
        Same colored islands are equal. We have 4 islands, but 2 of them are
        equal, So we have 3 distinct islands..

Constraints:
    1 <= N, M <= 500
    grid[i][j] == 0 or 1

Worked example:
    1. Place two separated horizontal length-two islands.
    2. Each has offsets (0, 0) and (0, 1), so there is one distinct shape.

Source:
https://takeuforward.org/practice/dsa/number-of-distinct-islands
"""

from typing import List

# =====================================================
# Brute Force:
# Approach: Track candidates in a set or frequency table.
# Pattern: Use stored candidates for membership checks.


class SolutionBruteForce:
    """
    Steps:
    - Use a set to store the unique shapes of islands. Use a 2D array to keep
      track of visited cells. Define directions for moving up, down, left, and
      right. Create a helper function to check if a cell is within the grid
      boundaries.
    - Traverse through the grid. If a cell contains a 1 and hasn't been visited,
      it indicates the start of a new island.
    - Use DFS to explore all cells of the island starting from the current cell.
      Track the relative positions of the cells in the island based on the
      starting cell. Mark cells as visited during the traversal to avoid
      revisiting them.

    Related: Surrounded Regions.
    """

    # DelRow and delCol for neighbors
    delRow = [-1, 0, 1, 0]
    delCol = [0, -1, 0, 1]

    # Helper function to check if a
    # cell is within boundaries
    def isValid(self, i, j, n, m):
        # Return false if cell is invalid
        if i < 0 or i >= n: return False
        if j < 0 or j >= m: return False
        # Return true if cell is valid
        return True

    # Function for DFS traversal of island
    def dfs(self, row, col, grid, visited,
            path, base_row, base_col):
        # Get the dimensions of grid
        n = len(grid)
        m = len(grid[0])

        # add relative position of current
        # cell with respect to the base cell
        path.append((row-base_row, col-base_col))

        # Traverse the 4 neighbors
        for i in range(4):
            # Get coordinates of new cell
            nRow = row + self.delRow[i]
            nCol = col + self.delCol[i]

            # Traverse unvisited, valid, land cell
            if (self.isValid(nRow, nCol, n, m) and
                grid[nRow][nCol] == 1 and
                not visited[nRow][nCol]):

                # Mark the cell as visited
                visited[nRow][nCol] = True

                # Recursively call DFS for the new cell
                self.dfs(nRow, nCol, grid, visited,
                         path, base_row, base_col)

        # Return after all neighbors are explored
        return

    # Function to count the count of
    # distinct islands in the given grid
    def countDistinctIslands(self, grid: List[List[int]]) -> int:

        # Get the dimensions of grid
        n = len(grid)
        m = len(grid[0])

        # 2-D Visited array
        visited = [[False for _ in range(m)] for _ in range(n)]

        # Set to store traversal of unique islands
        st = set()

        # Traverse the grid
        for i in range(n):
            for j in range(m):

                # Start BFS traversal if an
                # unvisited land cell is found
                if grid[i][j] == 1 and not visited[i][j]:

                    # Mark the cell as visited
                    visited[i][j] = True

                    # To store the path of cells
                    path = []

                    # Start DFS traversal from the cell
                    self.dfs(i, j, grid, visited, path, i, j)

                    # Add the path of explored island to the set
                    st.add(tuple(path))

        return len(st)

# TC: O(N*M*log(N*M)).
# SC: O(N*M).

# =====================================================
# Optimal:
# Approach: Record each island as coordinates relative to its start.
# Pattern: Translation changes absolute coordinates but leaves relative shape.


class Solution:
    """
    Steps:
    - We iterate over the grid. For every unvisited land cell, we start a DFS
      traversal, marking all connected cells as visited by converting them into
      water (0).
    - While traversing, we build a string that stores the relative positions of
      the island cells.
    - This string is inserted into the unordered_set.

    Related: Surrounded Regions.
    """

    # Direction vectors: up, left, down, right
    delRow = [-1, 0, 1, 0]
    delCol = [0, -1, 0, 1]

    # Check if cell (i, j) is within grid bounds
    def isValid(self, i, j, n, m):
        return 0 <= i < n and 0 <= j < m

    # DFS to explore island and encode shape
    def dfs(self, row, col, grid, baseRow, baseCol, shape):
        n = len(grid)
        m = len(grid[0])

        # Mark cell as visited
        grid[row][col] = 0

        # Encode relative position
        shape.append(f"{row - baseRow},{col - baseCol} ")

        # Explore four directions
        for d in range(4):
            nRow = row + self.delRow[d]
            nCol = col + self.delCol[d]
            if self.isValid(nRow, nCol, n, m) and grid[nRow][nCol] == 1:
                self.dfs(nRow, nCol, grid, baseRow, baseCol, shape)

    # Count distinct islands
    def countDistinctIslands(self, grid):
        n = len(grid)
        m = len(grid[0])
        shapes = set()

        # Traverse the grid
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    shape = []
                    self.dfs(i, j, grid, i, j, shape)
                    shapes.add(''.join(shape))
        return len(shapes)

# TC: O(N*M).
# SC: O(N*M).
