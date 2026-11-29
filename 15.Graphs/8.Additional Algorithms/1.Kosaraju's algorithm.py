"""
Kosaraju's algorithm

You are given a directed graph with V vertices, numbered from 0 to V - 1, and
its adjacency list Adj, where Adj[i] contains all vertices j such that there is
a directed edge from vertex i to vertex j.

Your task is to find the number of strongly connected components (SCCs) in the
graph.

Example 1:
    Input: V=5, Adj=[[2,3],[0],[1],[4],[]]
    Diagram:
                              (0)─
                         ────▶ │  ───
                      ───      │     ─────
                 ─────         │          ───
              ───              ▼             ────▶
          (1)◀────────────────(2)                 (3)
                                                   │
                                                   │
                                                   │
                                                   ▼
                                                  (4)
    Output: 3
    Explanation: Three strongly connected components are marked below:

Example 2:
    Input: V=8, Adj=[[1],[2],[0,3],[4],[5,7],[6],[4,7],[]]
    Diagram:
          (0)◀──────────(2)──────────▶(3)──────────▶(4)──────────▶(7)
           │            ↗                            │↖            ▲
           │           ╱                             │ ╲           │
           │          ╱                              │  ╲          │
           │         ╱                               │   ╲         │
           │        ╱                                │    ╲        │
           │       ╱                                 │     ╲       │
           │     ╱╱                                  │      ╲╲     │
           │    ╱                                    │        ╲    │
           │   ╱                                     │         ╲   │
           │  ╱                                      │          ╲  │
           │ ╱                                       │           ╲ │
           ▼╱                                        ▼            ╲│
          (1)                                       (5)──────────▶(6)
    Output: 4
    Explanation: Four strongly connected components are marked below:

Constraints:
    1 <= V <= 5000
    0 <= E <= (V*(V-1))
    0 <= a_i, b_i <= V-1

Worked example:
    1. With 0 and 1 mutually connected and an edge from 1 to 2, first group 0
       with 1.
    2. Vertex 2 has no return path, so it is a second component.

Source:
https://takeuforward.org/practice/dsa/kosaraju's-algorithm
"""

# =====================================================
# Solution:
# Approach: Order vertices by DFS finish time, then search the reversed graph.
# Pattern: Reversing edges and processing finish order isolates SCCs.


class Solution:
    """
    Steps:
    - Create a visited array to keep track of visited nodes and a stack to store
      nodes based on their finishing times during DFS traversal.
    - Perform a DFS on the original graph to determine the finishing times of
      nodes. Each node is pushed onto the stack after all its descendants are
      processed.
    - Reverse the edges of the original graph to create a transposed graph.
      Perform DFS on the transposed graph, starting from the nodes in the order
      defined by the stack (based on their finishing times from the first DFS).

    Related: Bridges in graph.
    """

    def dfs(self, node, vis, adj, st):
        # Mark the node as visited
        vis[node] = 1

        # Traverse all its neighbors
        for it in adj[node]:
            if not vis[it]:
                # Recursively perform DFS if not visited already
                self.dfs(it, vis, adj, st)

        # Push the node in stack
        st.append(node)

    def helperDFS(self, node, vis, adjT):
        # Mark the node as visited
        vis[node] = 1

        # Traverse all its neighbors
        for it in adjT[node]:
            if not vis[it]:
                # Recursively perform DFS if not already visited
                self.helperDFS(it, vis, adjT)

    def kosaraju(self, V, adj):
        # Visited array
        vis = [0] * V

        # Stack data structure
        st = []

        # Perform initial DFS to store the nodes
        # in stack based on their finishing time
        for i in range(V):
            if not vis[i]:
                self.dfs(i, vis, adj, st)

        # To store the reversed graph
        adjT = [[] for _ in range(V)]

        # Reverse all the edges of original
        # graph to the reversed graph
        for i in range(V):
            # Mark the node as unvisited
            vis[i] = 0

            # Add the reversed edge
            for it in adj[i]:
                adjT[it].append(i)

        # To store the count of strongly
        # connected components
        count = 0

        # Start DFS call from every unvisited
        # node based on their finishing time
        while st:
            # Get the node
            node = st.pop()

            # If not visited already
            if not vis[node]:
                count += 1
                self.helperDFS(node, vis, adjT)

        # Return the result
        return count

# TC: O(V+E).
# SC: O(V+E).
