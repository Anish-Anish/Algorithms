"""
Rotten Oranges

Given an n x m grid, where each cell has the following values :

2 - represents a rotten orange

1 - represents a Fresh orange

0 - represents an Empty Cell

Every minute, if a fresh orange is adjacent to a rotten orange in 4-direction (
upward, downwards, right, and left ) it becomes rotten.

Return the minimum number of minutes required such that none of the cells has a
Fresh Orange. If it's not possible, return -1.

Example 1:
    Input: grid = [ [2, 1, 1] , [0, 1, 1] , [1, 0, 1] ]
    Diagram:
        +---+---+---+
        | 2 | 1 | 1 |
        +---+---+---+
        | 0 | 1 | 1 |
        +---+---+---+
        | 1 | 0 | 1 |
        +---+---+---+
    Output: -1
    Explanation: Orange at (3,0) cannot be rotten.

Example 2:
    Input: grid = [ [2,1,1] , [1,1,0] , [0,1,1] ]
    Diagram:
        +---+---+---+
        | 2 | 1 | 1 |
        +---+---+---+
        | 1 | 1 | 0 |
        +---+---+---+
        | 0 | 1 | 1 |
        +---+---+---+
    Output: 4
    Explanation:

Constraints:
    1 <= n, m <= 500
    grid[i][j] == 0 or 1 or 2

Worked example:
    1. For [[2, 1, 1]], the left orange is already rotten.
    2. The middle rots after one minute and the right after two.

Source:
https://takeuforward.org/practice/dsa/rotten-oranges
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Run multi-source BFS from the initially rotten oranges.
# Pattern: Each BFS layer represents a minute of simultaneous spread.


class Solution:
    """
    Steps:
    - Traverse the grid and update the count of total oranges. If any cell
      containing rotten orange is found, add it to the queue.
    - Perform BFS to spread Rot. Continue until the queue is empty and for each
      level (each minute).
    - Record the size of the queue, which represents the number of rotten
      oranges at that moment. And update the count of rotten oranges by adding
      the size of the queue.

    Related: Number of enclaves.
    """

    # DelRow and delCol for neighbors
    delRow = [-1, 0, 1, 0]
    delCol = [0, 1, 0, -1]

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

    # Function to find number of minutes
    # so that all oranges get rotten
    def orangesRotting(self, grid):
        # Get the dimensions of grid
        n = len(grid)
        m = len(grid[0])

        # Variable to store time taken
        # to get all oranges rotten
        time = 0

        # Variable to store
        # total count of oranges
        total = 0

        # Variable to store count of
        # oranges that are rotten
        count = 0

        # Queue to perform BFS
        q = deque()

        # Traverse the grid
        for i in range(n):
            for j in range(m):

                # If cell contains orange,
                # increment total
                if grid[i][j] != 0:
                    total += 1

                # If cell contains rotten
                # orange, push in queue
                if grid[i][j] == 2:
                    q.append((i, j))

        # Perform BFS
        # Until the queue is empty
        while q:
            # Get the size of queue
            k = len(q)

            # Update count of rotten oranges
            count += k

            # Perform BFS for current level
            for _ in range(k):

                # Get the cell from queue
                row, col = q.popleft()

                # Traverse its 4 neighbors
                for i in range(4):

                    # Coordinates of new cell
                    nRow = row + self.delRow[i]
                    nCol = col + self.delCol[i]

                    # check for valid, unvisited
                    # cells having fresh oranges
                    if (self.isValid(nRow, nCol, n, m)
                        and grid[nRow][nCol] == 1):

                        # Mark the new orange as rotten
                        # and add it to the queue
                        grid[nRow][nCol] = 2
                        q.append((nRow, nCol))

            # If new oranges are rotten, then
            # the time must be incremented
            if q:
                time += 1

        # If all the oranges are rotten,
        # return the time taken
        if total == count:
            return time

        # Otherwise return -1
        return -1

# TC: O(N*M).
# SC: O(N*M).
