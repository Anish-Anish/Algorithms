"""
Bridges in graph

Given an undirected connected Graph with V vertices (Numbered from 0 to V-1) and
E edges. An edge is represented [a_i, b_i] denoting that there is an edge from
vertex a_i to b_i . An edge is called a bridge if its removal makes some vertex
unable to reach another vertex.

Return all bridges in the graph in any order.

Example 1:
    Input: V = 4, E = [ [0,1],[1,2],[2,0],[1,3] ]
    Diagram:
                          (0)
                         ╱ │
                      ╱╱╱  │
                     ╱     │
                  ╱╱╱      │
                 ╱       ─(2)
              ╱╱╱  ──────
             ╱─────
          (1)─────────────────────────────(3)
    Output: [ [1, 3] ]
    Explanation: The edge [1, 3] is the critical edge because if we remove the
        edge the graph will be divided into 2 components.

Example 2:
    Input: V = 3, E = [[0,1],[1,2],[2,0]]
        Result: []
    Explanation: There no bridges in the graph.
    Diagram:
                      (0)
                     ╱   ╲
                  ╱╱╱     ╲╲╲
                 ╱           ╲
              ╱╱╱             ╲╲╲
             ╱                   ╲
          (1)─────────────────────(2)

Constraints:
    2 <= V, E <= 10^4
    0 <= a_i, b_i <= V - 1

Worked example:
    1. In a triangle on 0, 1, 2 with a tail edge 2-3, triangle edges have
       alternate paths.
    2. Removing 2-3 isolates 3, so 2-3 is the only bridge.

Source:
https://takeuforward.org/practice/dsa/bridges-in-graph
"""

# =====================================================
# Solution:
# Approach: Compare DFS discovery times with reachable low-link times.
# Pattern: A child unable to reach its parent's side makes that edge a bridge.


class Solution:
    """
    Steps:
    - Begin DFS from an arbitrary node (node 0 or any other if the graph has
      multiple components). Set the parent of the starting node to -1
      (indicating no parent).
    - For each node, mark it as visited and set its discovery and lowest time to
      the current timer value, then increment the timer.
    - Process Neighbors: For each neighbor of the current node.

    Related: Kosaraju's algorithm.
    """

    def __init__(self):
        self.timer = 1

    def dfs(self, node, parent, vis, adj, tin, low, bridges):
        # Mark the node as visited
        vis[node] = 1

        # Time of insertion and the lowest time of
        # insert for node will be the current time
        tin[node] = low[node] = self.timer

        # Increment the current time
        self.timer += 1

        # Traverse all its neighbors
        for it in adj[node]:
            # Skip the parent
            if it == parent:
                continue

            # If a neighbor is not visited
            if vis[it] == 0:
                # Make a recursive DFS call
                self.dfs(it, node, vis, adj, tin, low, bridges)

                # Once the recursive DFS call returns, update
                # the lowest time of insertion for the node
                low[node] = min(low[it], low[node])

                # If the lowest time of insertion of the
                # neighbor is found to be greater than the
                # time of insertion of the node
                if low[it] > tin[node]:
                    # The edge represents a bridge
                    bridges.append([it, node])
            else:
                # Update the lowest time of insertion of the node
                low[node] = min(low[node], tin[it])

    def criticalConnections(self, n, connections):
        # Adjacency list
        adj = [[] for _ in range(n)]

        # Add all the edges to the adjacency list
        for u, v in connections:
            adj[u].append(v)
            adj[v].append(u)

        # Visited array
        vis = [0] * n

        # To store the time of insertion (discovery time) of nodes
        tin = [0] * n

        # To store the lowest time of insert of the nodes
        low = [0] * n

        # To store the bridges of the graph
        bridges = []

        # Start a DFS traversal from node 0 with its parent as -1
        self.dfs(0, -1, vis, adj, tin, low, bridges)

        # Return the computed result
        return bridges

# TC: O(V+E).
# SC: O(V).
