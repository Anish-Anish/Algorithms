"""
Path with minimum effort

A hiker is preparing for an upcoming hike. Given heights, a 2D array of size
rows x columns, where heights[row][col] represents the height of the cell (row,
col). The hiker is situated in the top-left cell, (0, 0), and hopes to travel to
the bottom-right cell, (rows-1, columns-1) (i.e.,0-indexed). He can move up,
down, left, or right. He wishes to find a route that requires the minimum
effort.

A route's effort is the maximum absolute difference in heights between two
consecutive cells of the route.

Example 1:
    Input: heights = [[1,2,2],[3,8,2],[5,3,5]]
    Output: 2
    Explanation: The route of [1,3,5,3,5] has a maximum absolute difference of 2
        in consecutive cells. This is better than the route of [1,2,2,2,5],
        where the maximum absolute difference is 3.

Example 2:
    Input: heights = [[1,2,3],[3,8,4],[5,3,5]]
    Output: 1
    Explanation: The route of [1,2,3,4,5] has a maximum absolute difference of 1
        in consecutive cells, which is better than route [1,3,5,3,5].

Constraints:
    rows == heights.length
    columns == heights[i].length
    1 <= rows, columns <= 100
    1 <= heights[i][j] <= 10^6

Worked example:
    1. In heights [[1, 4], [2, 3]], right then down needs effort 3.
    2. Down then right changes height by 1 at each step. The minimum effort is
       1.

Source:
https://takeuforward.org/practice/dsa/path-with-minimum-effort
"""

import heapq

# =====================================================
# Solution:
# Approach: Use a priority frontier with the largest edge effort so far.
# Pattern: An extension's cost is the maximum of the old effort and new edge.


class Solution:
    """
    Steps:
    - Define arrays to represent possible movement directions: up, down, left,
      and right. Create a matrix to track the minimum effort needed to reach
      each cell, initialized to a very large value.
    - For each neighboring cell, calculate the effort required to move there,
      considering the maximum height difference encountered so far. Update the
      tracking matrix if this path offers a smaller maximum effort to reach the
      neighbor.
    - Push the neighboring cell with the updated effort into the priority queue.
      Continue this process until the queue is empty or the destination is
      reached.

    Related: Shortest Distance in a Binary Maze.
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

    # Function to determine minimum efforts
    # to go from top-left to bottom-right
    def MinimumEffort(self, heights):

        # Get the dimensions of grid
        n = len(heights)
        m = len(heights[0])

        # To store maximum difference
        maxDiff = [[float('inf')] * m for _ in range(n)]

        # Min-Heap storing the pair:
        # {diff, {row of cell, column of cell}}
        pq = []

        # Mark the initial position as 0
        maxDiff[0][0] = 0

        # Push the starting cell to min-heap
        heapq.heappush(pq, (0, 0, 0))

        # Until the min-heap is not empty
        while pq:

            # Get the cell with minimum
            # difference (effort)
            diff, row, col = heapq.heappop(pq)

            # If the destination cell is reached,
            # return the difference
            if row == n-1 and col == m-1:
                return diff

            # Traverse its neighbors
            for i in range(4):

                # Get the coordinates
                # of neighboring cell
                newRow = row + self.delRow[i]
                newCol = col + self.delCol[i]

                # Check if the cell is valid
                if self.isValid(newRow, newCol, n, m):

                    # Get the current difference
                    # in heights of cells
                    currDiff = abs(heights[newRow][newCol] -
                                   heights[row][col])

                    # Check if the current difference is
                    # less than earlier known difference
                    if (max(currDiff, diff) <
                        maxDiff[newRow][newCol]):

                        # Store the current difference
                        maxDiff[newRow][newCol] = max(currDiff, diff)

                        # Add the new pair found in the min-heap
                        (
                            heapq.heappush(pq, (max(currDiff, diff), newRow,
                            newCol))
                        )

        # Return -1
        return -1

# TC: O(N*M*log(N*M)).
# SC: O(N*M).
