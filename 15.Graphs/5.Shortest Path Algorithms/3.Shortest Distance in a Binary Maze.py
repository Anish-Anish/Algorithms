"""
Shortest Distance in a Binary Maze

Given an n x m matrix grid where each cell contains either 0 or 1, determine the
shortest distance between a source cell and a destination cell. You can move to
an adjacent cell (up, down, left, or right) if that adjacent cell has a value of
1. The path can only be created out of cells containing 1. If the destination
cell is not reachable from the source cell, return -1.

Example 1:
    Input: grid = [[1, 1, 1, 1],[1, 1, 0, 1],[1, 1, 1, 1],[1, 1, 0, 0],[1, 0, 0,
        1]], source = [0, 1], destination = [2, 2]
    Output: 3
    Explanation: The shortest path from (0, 1) to (2, 2) is:
        Move down to (1, 1)
        Move down to (2, 1)
        Move right to (2, 2)
        Thus, the shortest distance is 3

Example 2:
    Input: grid = [[1, 1, 1, 1, 1],[1, 1, 1, 1, 1],[1, 1, 1, 1, 0],[1, 0, 1, 0,
        1]], source = [0, 0], destination = [3, 4]
    Output: -1
    Explanation:
        Since, there is no path possible between the source cell and the
        destination cell, hence we return -1.

Constraints:
    1 <= n, m <= 500
    grid[i][j] == 0 or grid[i][j] == 1
    The source and destination cells are always inside the given matrix.
    The source and destination cells are always traversable, i.e.,
        grid[source.first][source.second] = 1 and
        grid[destination.first][destination.second] = 1.

Worked example:
    1. In [[1, 1], [0, 1]], start at (0, 0) and aim for (1, 1).
    2. Move right and then down in two steps, avoiding the blocked cell.

Source:
https://takeuforward.org/practice/dsa/shortest-path-with-minimum-effort
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Use BFS over walkable grid cells.
# Pattern: Orthogonal moves have equal costs, so visit cells in distance order.


class Solution:
    """
    Steps:
    - Create a queue to facilitate BFS traversal. Each element in the queue
      stores the distance from the source and the coordinates of the cell.
      Determine the dimensions of the grid.
    - Create a distance matrix initialized to infinity to store the shortest
      distance from the source to each cell. Set the distance of the source cell
      to 0 and add it to the queue.
    - While the queue is not empty, process each cell.

    Related: Print Shortest Path.
    """

    # Delta row and column array
    delRow = [-1, 0, 1, 0]
    delCol = [0, -1, 0, 1]

    # Function to check if a cell is valid
    def isValid(self, row, col, n, m):
        # Return false if the cell is invalid
        if row < 0 or row >= n: return False
        if col < 0 or col >= m: return False
        # Return true if the cell is valid
        return True

    # Function to determine the shortest distance
    # between source and destination
    def shortestPath(self, grid, source, destination):
        # Edge Case
        if source == destination:
            return 0

        # Queue data structure to store the pairs of the
        # form: {dist, {coordinates of cell}}
        q = deque()

        # Dimensions of grid
        n = len(grid)
        m = len(grid[0])

        # Distance matrix
        dist = [[float('inf')] * m for _ in range(n)]

        # Distance of source from itself is zero
        dist[source[0]][source[1]] = 0

        # Add the source to queue
        q.append((0, source[0], source[1]))

        # Until the queue is empty
        while q:
            # Get the element
            dis, row, col = q.popleft()

            # Iterate through all the neighbors
            for i in range(4):
                # Coordinates of the new cell
                newRow = row + self.delRow[i]
                newCol = col + self.delCol[i]

                # Checking the validity of the cell and
                # updating if a shorter distance is found
                if (self.isValid(newRow, newCol, n, m) and
                    grid[newRow][newCol] == 1 and
                    dis + 1 < dist[newRow][newCol]):

                    # Update the distance
                    dist[newRow][newCol] = 1 + dis

                    # Return the distance if the destination is reached
                    if (newRow, newCol) == destination:
                        return dis + 1

                    # Add the new cell to queue
                    q.append((1 + dis, newRow, newCol))

        # If no path is found from source to destination
        return -1

# TC: O(N*M).
# SC: O(N*M).
