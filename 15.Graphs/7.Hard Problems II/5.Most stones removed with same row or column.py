"""
Most stones removed with same row or column

There are n stones at integer coordinate points on a 2D plane, with at most one
stone per coordinate point. Some stones need to be removed.A stone can be
removed if it shares the same row or the same column as another stone that has
not been removed.

Given an array of stones of length n where stones[i] = [x_i, y_i] represents the
location of the ith stone, return the maximum possible number of stones that can
be removed.

Example 1:
    Input: n=6, stones = [[0, 0],[ 0, 1], [1, 0],[1, 2],[2, 1],[2, 2]]
    Output: 5
    Explanation: One of the many ways to remove 5 stones is to remove the
        following stones:
        [0,0], [1,0], [0,1], [2,1], [1,2]

Example 2:
    Input: n = 6, stones = [[0, 0], [0, 2], [1, 3], [3, 1], [3, 2], [4, 3]]
    Output: 4
    Explanation: We can remove the following stones: [0,0], [0,2], [1,3], [3,1]

Constraints:
    1 <= n <=1000
    0 <= x[i], y[i]<= 10^4
    No two stones are at same position.

Worked example:
    1. Stones (0, 0), (0, 1), and (1, 1) form one group.
    2. Remove two in an order that always leaves a row or column neighbor.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Graphs / Hard Problems II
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

# =====================================================
# Solution:
# Approach: Connect stones sharing rows or columns and count components.
# Pattern: Each connected group can be reduced to one surviving stone.


class Solution:
    """
    Steps:
    - Traverse the list of stones to find the maximum row and column indices.
      This helps in defining the size of the Disjoint Set data structure.
    - Create a Disjoint Set data structure large enough to accommodate all rows
      and columns. Each row and column is treated as a separate node.
    - For each stone, treat its row and column as nodes and unite them using the
      union by size method. This ensures that stones sharing the same row or
      column are in the same connected component.

    Related: Making a large island.
    """

    # Function to remove maximum stones
    def maxRemove(self, stones, n):
        # To store the maximum row and column having a stone
        maxRow = 0
        maxCol = 0

        # Iterate on all the nodes
        for it in stones:
            maxRow = max(maxRow, it[0])
            maxCol = max(maxCol, it[1])

        # Disjoint Set data structure
        ds = DisjointSet(maxRow + maxCol + 1)

        # To store the nodes having a stone in Disjoint Set
        stoneNodes = {}

        # Iterate on all stones
        for it in stones:
            # Row number
            nodeRow = it[0]

            # Converted column number
            nodeCol = it[1] + maxRow + 1

            # United two nodes
            ds.unionBySize(nodeRow, nodeCol)

            # Add the nodes to the map
            stoneNodes[nodeRow] = 1
            stoneNodes[nodeCol] = 1

        # To store the number of connected components
        k = 0

        # Iterate on the set
        for key in stoneNodes:
            # Increment the count if a new component is found
            if ds.findUPar(key) == key:
                k += 1

        # Return the answer
        return n - k

# TC: O(N).
# SC: O(Max Row number + Max Column number).
