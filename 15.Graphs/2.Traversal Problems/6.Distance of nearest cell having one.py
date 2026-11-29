"""
Distance of nearest cell having one

Given a binary grid of N x M. Find the distance of the nearest 1 in the grid for
each cell.

The distance is calculated as |i1 - i2| + |j1 - j2|, where i1, j1 are the row
number and column number of the current cell, and i2, j2 are the row number and
column number of the nearest cell having value 1.

Example 1:
    Input: grid = [ [0, 1, 1, 0], [1, 1, 0, 0], [0, 0, 1, 1] ]
    Diagram:
        +---+---+---+---+
        | 0 | 1 | 1 | 0 |
        +---+---+---+---+
        | 1 | 1 | 0 | 0 |
        +---+---+---+---+
        | 0 | 0 | 1 | 1 |
        +---+---+---+---+
    Output: [ [1, 0, 0, 1], [0, 0, 1, 1], [1, 1, 0, 0] ]
    Explanation: 0's at (0,0), (0,3), (1,2), (1,3), (2,0) and (2,1) are at a
        distance of 1 from 1's at (0,1),(0,2), (0,2), (2,3), (1,0) and (1,1)
        respectively.

Example 2:
    Input: grid = [ [1, 0, 1], [1, 1, 0], [1, 0, 0] ]
    Output: [ [0, 1, 0], [0, 0, 1], [0, 1, 2] ]
    Explanation: 0's at (0,1), (1,2), (2,1) and (2,2) are at a distance of 1, 1,
        1 and 2 from 1's at (0,0),(0,2), (2,0) and (1,1) respectively.

Constraints:
    1 <= N, M <= 500
    grid[i][j] == 0 or 1
    There is atleast one 1 in the grid

Worked example:
    1. With grid [[1, 0], [0, 0]], distances spread from the upper-left one.
    2. The distance grid becomes [[0, 1], [1, 2]].

Source:
https://takeuforward.org/practice/dsa/distance-of-nearest-cell-having-one
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Start BFS from every cell containing a one.
# Pattern: The first visit from any source gives the nearest source distance.


class Solution:
    """
    Steps:
    - Create two matrices: one for keeping track of visited cells and another
      for storing distances. Use a queue to facilitate the Breadth-First Search
      (BFS).
    - Traverse the entire grid. For each cell that contains a '1', mark it as
      visited, set its distance to 0, and add it to the queue with a step count
      of 0.
    - While the queue is not empty, repeat the following steps.

    Related: Rotten Oranges.
    """

    # delRow and delCol for neighbors
    delRow = [-1, 0, 1, 0]
    delCol = [0, 1, 0, -1]

    # Helper Function to check if a
    # the cell is within boundaries
    def isValid(self, i, j, n, m):
        # Return false if the cell is invalid
        if i < 0 or i >= n: return False
        if j < 0 or j >= m: return False

        # Return true if the cell is valid
        return True

    # Function to find the distance of the
    # nearest 1 in the grid for each cell.
    def nearest(self, grid):

        # Determine the dimensions
        n = len(grid)
        m = len(grid[0])

        # visited and distance matrix
        vis = [[0 for _ in range(m)] for _ in range(n)]
        dist = [[0 for _ in range(m)] for _ in range(n)]

        # Queue to store the pair {coordinates, steps}
        q = deque()

        # Traverse the matrix
        for i in range(n):
            for j in range(m):

                # Start BFS if the cell contains 1
                if grid[i][j] == 1:
                    q.append(((i, j), 0))
                    vis[i][j] = 1
                else:
                    # mark unvisited
                    vis[i][j] = 0

        # Traverse till the queue becomes empty
        while q:

            # Determine the top of the queue
            it = q.popleft()

            # Determine the coordinates of the cell
            row, col = it[0]

            # Get the steps
            steps = it[1]

            # Update the distance matrix
            dist[row][col] = steps

            # Traverse the 4 neighbors
            for i in range(4):

                # Coordinates of new cell
                nRow = row + self.delRow[i]
                nCol = col + self.delCol[i]

                # Check for valid, unvisited cell
                if (self.isValid(nRow, nCol, n, m) and
                    vis[nRow][nCol] == 0):

                    # Mark the cell as visited
                    vis[nRow][nCol] = 1
                    q.append(((nRow, nCol), steps + 1))

        # return distance matrix
        return dist

# TC: O(N*M).
# SC: O(N*M).
