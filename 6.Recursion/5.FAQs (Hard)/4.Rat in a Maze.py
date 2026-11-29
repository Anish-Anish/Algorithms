"""
Rat in a Maze

Given a grid of dimensions n x n. A rat is placed at coordinates (0, 0) and
wants to reach at coordinates (n-1, n-1).

Find all possible paths that rat can take to travel from (0, 0) to (n-1, n-1).
The directions in which rat can move are 'U' (up) , 'D' (down) , 'L' (left) ,
'R' (right).

The value 0 in grid denotes that the cell is blocked and rat cannot use that
cell for travelling, whereas value 1 represents that rat can travel through the
cell. If the cell (0, 0) has 0 value, then mouse cannot move to any other cell.

Note :

In a path no cell can be visited more than once.
If there is no possible path then return empty vector.

Example 1:
    Input: n = 4 , grid = [ [1, 0, 0, 0] , [1, 1, 0, 1], [1, 1, 0, 0], [0, 1, 1,
        1] ]
    Output: [ "DDRDRR" , "DRDDRR" ]
    Explanation:
        The rat has two different path to reach (3, 3).
        The first path is (0, 0) => (1, 0) => (2, 0) => (2, 1) => (3, 1) => (3,
        2) => (3, 3).
        The second path is (0,0) => (1,0) => (1,1) => (2,1) => (3,1) => (3,2) =>
        (3,3).

Example 2:
    Input: n = 2 , grid = [ [1, 0] , [1, 0] ]
    Output: [ ]
    Explanation:
        There is no path that rat can choose to travel from (0,0) to (1,1).

Constraints:
    2 <= n <= 5
    0 <= grid[i][j] <= 1

Worked example:
    1. For grid [[1, 0], [1, 1]], the right neighbor of the start is blocked.
    2. Move down, then right. The only path is "DR".

Source: https://takeuforward.org/practice/dsa/rat-in-a-maze
"""

# =====================================================
# Solution:
# Approach: Backtrack over four moves, marking and restoring grid cells.
# Pattern: To list paths without revisits, a visited mark belongs to one branch.


class Solution:
    """
    Steps:
    - Reject blocked endpoints and try moves from the start.
    - Temporarily mark each visited cell as blocked and undo that mark on
      return.
    - Record paths at the destination and sort their direction strings.

    Related: Word Search.
    """

    def __init__(self):
        self.result = []

    # Recursive function to find paths
    def path(self, m, x, y, dir, n):
        # If destination is reached, add path to result
        if x == n - 1 and y == n - 1:
            self.result.append(dir)
            return

        # If cell is blocked, return
        if m[x][y] == 0:
            return

        # Mark cell as visited by setting it to 0
        m[x][y] = 0

        # Move up if possible
        if x > 0:
            self.path(m, x - 1, y, dir + 'U', n)
        # Move left if possible
        if y > 0:
            self.path(m, x, y - 1, dir + 'L', n)
        # Move down if possible
        if x < n - 1:
            self.path(m, x + 1, y, dir + 'D', n)
        # Move right if possible
        if y < n - 1:
            self.path(m, x, y + 1, dir + 'R', n)

        # Unmark cell as visited by setting it to 1
        m[x][y] = 1

    def findPath(self, grid):
        n = len(grid)
        self.result = []

        # If starting or ending cell is blocked, return empty result
        if grid[0][0] == 0 or grid[n - 1][n - 1] == 0:
            return self.result

        # Start finding paths from (0, 0)
        self.path(grid, 0, 0, "", n)

        # Sort the result paths
        self.result.sort()

        return self.result

# TC: O(4^(n^2)) search states, plus path materialization.
# SC: O(n^2) recursion depth, plus paths and output.
