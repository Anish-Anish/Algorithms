"""
M Coloring Problem

Given an integer M and an undirected graph with N vertices (zero indexed) and
Edges. The goal is to determine whether the graph can be colored with a maximum
of M colors so that no two of its adjacent vertices have the same color applied
to them.

In this context, coloring a graph refers to giving each vertex a different
color. If the coloring of vertices is possible then return true, otherwise
return false.

Example 1:
    Input: N = 4 , M = 3 , Edges = [ (0, 1) , (1, 2) , (2, 3) , (3, 0) , (0, 2)
        ]
    Output: true
    Explanation:
        Consider the three colors to be red, green, blue.
        We can color the vertex 0 with red, vertex 1 with blue, vertex 2 with
        green, vertex 3 with blue.
        In this way we can color graph using 3 colors at most.

Example 2:
    Input: N = 3 , M = 2 , Edges = [ (0, 1) , (1, 2) , (0, 2) ]
    Output: false
    Explanation:
        Consider the two colors to be red, green.
        We can color the vertex 0 with red, vertex 1 with green.
        As the vertex 2 is adjacent to both vertex 1 and 0 , so we cannot color
        with red and green.
        Hence as we could not color all vertex of graph we return false.

Constraints:
    1 <= N <= 20
    1 <= E <= (N*(N-1)/2)
    1 <= M <= N

Worked example:
    1. A triangle has edges [0, 1], [1, 2], and [0, 2].
    2. With two colors, vertex 2 sees both colors on its neighbors, so coloring
       fails.

Source: https://takeuforward.org/practice/dsa/m-coloring-problem
"""

# =====================================================
# Solution:
# Approach: Backtrack over vertex colors with adjacency checks.
# Pattern: A partial coloring can reject a color as soon as a neighbor uses it.


class Solution:
    """
    Steps:
    - Build adjacency lists for the undirected graph.
    - Try colors unused by already-colored neighbors.
    - Undo failed assignments; stop when all vertices are colored.

    Related: N Queen.
    """

    def isSafe(self, col, node, colors, adj):
        # Function to check if it's safe to color the node with a given color
        # Check adjacent nodes
        for neighbor in adj[node]:
            # If an adjacent node has the same color
            if colors[neighbor] == col:
                return False
        return True # Safe to color

    def solve(self, node, m, n, colors, adj):
        # Recursive function to solve graph coloring problem
        # If all nodes are colored
        if n == node:
            return True
        # Try all colors from 1 to m
        for i in range(1, m + 1):
            # Check if it is safe to color the node with color i
            if self.isSafe(i, node, colors, adj):
                colors[node] = i # Assign color i to node
                # Recursively try to color the next node
                if self.solve(node + 1, m, n, colors, adj):
                    return True
                colors[node] = 0 # Reset color if it doesn't lead to a solution
        return False # No color can be assigned

    def graphColoring(self, edges, m, n):
        # Function to check if the graph can be colored with m colors
        # Create adjacency list representation of the graph
        adj = [[] for _ in range(n)]
        # Build the graph from edges
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])

        colors = [0] * n # Initialize all colors to 0 (uncolored)
        # Start solving from the first node
        return self.solve(0, m, n, colors, adj)

# TC: O(n * m^n + E) worst case.
# SC: O(n + E) for adjacency, colors, and recursion.
