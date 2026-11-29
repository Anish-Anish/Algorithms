"""
Making a large island

Given an n x n binary matrix grid, it is allowed to change at most one 0 to 1. A
group of connected 1s forms an island, where two 1s are connected if they share
one of their sides.

Return the size of the largest island in the grid after applying this operation.

Example 1:
    Input: grid = [[1,0],[0,1]]
    Output: 3
    Explanation: We change any one 0 to 1 and connect two 1s, then we get an
        island with maximum area = 3.

Example 2:
    Input: grid = [[1,1],[1,1]]
    Output: 4
    Explanation: The largest island already exists with size 4.

Constraints:
    1 <= n <= 500
    0 <= grid[i][j] <= 1

Worked example:
    1. For [[1, 0], [0, 1]], flip the upper-right cell.
    2. It connects the two separate ones into an island of size 3.

Source:
https://takeuforward.org/practice/dsa/making-a-large-island
"""

class DisjointSet:
    # To store the ranks, parents and
    # sizes of different set of vertices
    def __init__(self, n):
        self.rank = [0] * (n + 1)
        self.parent = [i for i in range(n + 1)]
        self.size = [1] * (n + 1)

    # Function to find ultimate parent
    def findUPar(self, node):
        if node == self.parent[node]:
            return node
        self.parent[node] = self.findUPar(self.parent[node])
        return self.parent[node]

    # Function to implement union by rank
    def unionByRank(self, u, v):
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)
        if ulp_u == ulp_v:
            return
        if self.rank[ulp_u] < self.rank[ulp_v]:
            self.parent[ulp_u] = ulp_v
        elif self.rank[ulp_v] < self.rank[ulp_u]:
            self.parent[ulp_v] = ulp_u
        else:
            self.parent[ulp_v] = ulp_u
            self.rank[ulp_u] += 1

    # Function to implement union by size
    def unionBySize(self, u, v):
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)
        if ulp_u == ulp_v:
            return
        if self.size[ulp_u] < self.size[ulp_v]:
            self.parent[ulp_u] = ulp_v
            self.size[ulp_v] += self.size[ulp_u]
        else:
            self.parent[ulp_v] = ulp_u
            self.size[ulp_u] += self.size[ulp_v]

    def getSize(self, node):
        return self.size[self.findUPar(node)]

# =====================================================
# Solution:
# Approach: Measure island sizes and test each zero against neighboring roots.
# Pattern: A flipped cell joins each adjacent component only once.


class Solution:
    """
    Steps:
    - Create a Disjoint Set data structure to manage connected components
      (islands) in the grid. Each cell is treated as a separate component
      initially.
    - Traverse through the grid to identify initial islands (connected 1s) and
      perform union operations to merge adjacent land cells into the same
      component using the union by size method.
    - Traverse the grid again to consider each 0 cell, and determine the
      potential island size if this 0 is changed to 1.

    Related: Number of islands II.
    """

    # DelRow and delCol for neighbors
    delRow = [-1, 0, 1, 0]
    delCol = [0, 1, 0, -1]

    # Helper function to check if a
    # pixel is within boundaries
    def isValid(self, i, j, n):
        # Return false if pixel is invalid
        if i < 0 or i >= n:
            return False
        if j < 0 or j >= n:
            return False
        # Return true if pixel is valid
        return True

    # Function to add initial islands to the
    # disjoint set data structure
    def addInitialIslands(self, grid, ds, n):
        # Traverse all the cells in the grid
        for row in range(n):
            for col in range(n):
                # If the cell is not land, skip
                if grid[row][col] == 0:
                    continue

                # Traverse on all the neighbors
                for ind in range(4):
                    # Get the coordinates of neighbor
                    newRow = row + self.delRow[ind]
                    newCol = col + self.delCol[ind]

                    # If the cell is valid and a land cell
                    if (self.isValid(newRow, newCol, n) and
                        grid[newRow][newCol] == 1):

                        # Get the number for node
                        nodeNo = row * n + col
                        # Get the number for neighbor
                        adjNodeNo = newRow * n + newCol

                        # Take union of both nodes as
                        # they are part of the same island
                        ds.unionBySize(nodeNo, adjNodeNo)

    # Function to get the size of the largest island
    def largestIsland(self, grid):
        # Dimensions of grid
        n = len(grid)

        # Disjoint set data structure
        ds = DisjointSet(n * n)

        # Function call to add initial
        # islands in the disjoint set
        self.addInitialIslands(grid, ds, n)

        # To store the answer
        ans = 0

        # Traverse on the grid
        for row in range(n):
            for col in range(n):
                # If the cell is a land cell, skip
                if grid[row][col] == 1:
                    continue

                # Set to store the ultimate
                # parents of neighboring islands
                components = set()

                # Traverse on all its neighbors
                for ind in range(4):
                    # Coordinates of neighboring cell
                    newRow = row + self.delRow[ind]
                    newCol = col + self.delCol[ind]

                    if (self.isValid(newRow, newCol, n) and
                        grid[newRow][newCol] == 1):
                        # Perform union and store
                        # ultimate parent in the set
                        nodeNumber = newRow * n + newCol
                        components.add(ds.findUPar(nodeNumber))

                # To store the size of current largest island
                sizeTotal = 0

                # Iterate on all the neighboring ultimate parents
                for parent in components:
                    # Update the size
                    sizeTotal += ds.getSize(parent)

                # Store the maximum size of island
                ans = max(ans, sizeTotal + 1)

        # Edge case
        for cellNo in range(n * n):
            # Keep the answer updated
            ans = max(ans, ds.getSize(cellNo))

        # Return the answer
        return ans

# TC: O(N^2).
# SC: O(N^2).
