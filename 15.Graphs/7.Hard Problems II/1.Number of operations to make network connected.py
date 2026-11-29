"""
Number of operations to make network connected

Given a graph with n vertices and m edges. The graph is represented by an array
Edges, where Edge[i] = [a, b] indicates an edge between vertices a and b. One
edge can be removed from anywhere and added between any two vertices in one
operation. Find the minimum number of operations that will be required to make
the graph connected. If it is not possible to make the graph connected, return
-1.

Example 1:
    Input: n = 4, Edge =[ [0, 1], [ 0, 2], [1, 2]]
    Diagram:
                  (0)
                  ╱ ╲
                ╱╱   ╲            (3)
               ╱      ╲╲
             ╱╱         ╲
            ╱            ╲
          (1)────────────(2)
    Output: 1
    Explanation: We need a minimum of 1 operation to make the two components
        connected. We can remove the edge (1,2) and add the edge between node 2
        and node 3 like the following:

Example 2:
    Input: n = 9, Edge = [[0,1],[0,2],[0,3],[1,2],[2,3],[4,5],[5,6],[7,8]]
    Diagram:
               (1)──────────(2)         (4)───────────(5)         (7)
               ╱          ╱╱╱│                         ╱           │
               ╱         ╱   │                        ╱            │
              ╱       ╱╱╱    │                        ╱            │
              ╱      ╱       │                       ╱             │
             ╱    ╱╱╱        │                       ╱             │
             ╱   ╱           │                       ╱             │
            ╱ ╱╱╱            │                      ╱              │
            ╱╱               │                      ╱              │
          (0)─               │                      ╱              │
              ────           │                     ╱               │
                  ─────      │                     ╱               │
                       ────  │                    ╱                │
                           ─(3)                  (6)              (8)
    Output: 2
    Explanation: We need a minimum of 2 operations to make the two components
        connected. We can remove the edge (0,2) and add the edge between node 3
        and node 4 and we can remove the edge (0,3) and add it between nodes 6
        and 8 like the following:

Constraints:
    1 <= n <= 10^4
    1 <= Edge.length <= 10^4
    Edge[i].length == 2

Worked example:
    1. Three computers form a triangle and the fourth is isolated.
    2. Reuse one cycle edge to attach the isolated computer. One operation is
       enough.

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

n = 4

# =====================================================
# Solution:
# Approach: Count connected components and spare edges.
# Pattern: Connecting c components takes c - 1 cables that can be reassigned.


class Solution:
    """
    Steps:
    - Check if it is possible to connect the graph or not. If found not
      possible, return -1.
    - Initialize a Disjoint Set to manage connected components.
    - Process each edge to unify connected vertices.

    Related: Accounts merge.
    """

    # Function to get the number of
    # operations to make network connected
    def solve(self, n, Edge):

        # Get the number of edges
        size = len(Edge)

        # Return -1 if connecting all
        # vertices is not possible
        if size < n - 1:
            return -1

        # Disjoint Set data structure
        ds = DisjointSet(n)

        # Add all the edges in the set
        for i in range(size):
            ds.unionByRank(Edge[i][0], Edge[i][1])

        # To store count of required edges
        count = 0

        # Finding the number of components
        for i in range(n):
            if ds.parent[i] == i:
                count += 1

        # Return the result
        return count - 1

# TC: O(N+M).
# SC: O(N).
