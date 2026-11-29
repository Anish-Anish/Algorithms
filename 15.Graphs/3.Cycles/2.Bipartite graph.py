"""
Bipartite graph

Given an undirected graph with V vertices labeled from 0 to V-1. The graph is
represented using an 2D vector edges ,where edges[i] represent an undirected
edge between edges[i][0] and edges[i][1]. Determine if the graph is bipartite or
not.

A graph is bipartite if the nodes can be partitioned into two independent sets A
and B such that every edge in the graph connects a node in set A and a node in
set B.

Example 1:
    Input: V=4, edges = [ [0, 1], [0, 3], [1, 2], [2, 3] ]
    Diagram:
          (0)─────────────────────────────(1)
           │                               │
           │                               │
           │                               │
           │                               │
           │                               │
           │                               │
           │                               │
          (3)─────────────────────────────(2)
    Output: True
    Explanation: The given graph is bipartite since, we can partition the nodes
        into two sets: {0, 2} and {1, 3}.

Example 2:
    Input: V=4, edges = [ [0, 1], [0, 2], [0, 3], [2, 1], [3, 2] ]
    Output: False
    Explanation: The graph is not bipartite. If we attempt to partition the
        nodes into two sets, we encounter an edge that connects two nodes within
        the same set, which violates the bipartite property.

Constraints:
    E=number of edges
    1 <= V, E <= 10^4

Worked example:
    1. Try to color a triangle. If 0 has color A, both its neighbors need color
       B.
    2. Those two neighbors share an edge, so the graph is not bipartite.

Source:
https://takeuforward.org/practice/dsa/bipartite-graph
"""

from collections import deque

# =====================================================
# BFS:
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class SolutionBFS:
    """
    Steps:
    - Initialize a color array with all nodes initially uncolored represented by
      -1. Green and Yellow colors will be represented as integer value 0 and 1
      respectively.
    - Start the BFS traversal from an unvisited node and perform the following
      steps.
    - If a node is uncolored, color it with alternating colors.

    Related: Detect a cycle in an undirected graph.
    """

    # Function to perform BFS traversal and color
    # the nodes with alternate colors in a component
    def bfs(self, start, adj, color):
        q = deque([start])
        color[start] = 0  # Mark it with a color

        # While queue is not empty
        while q:
            node = q.popleft()

            # Traverse all its neighbors
            for it in adj[node]:
                # If not already colored
                if color[it] == -1:
                    # Color it with opposite color
                    color[it] = 1 - color[node]
                    q.append(it)
                # Else if the neighbor has the same color as node
                elif color[it] == color[node]:
                    # Return false, as the component is not bipartite
                    return False
        return True  # The component is bipartite

    # Function to check if the given graph is bipartite
    def isBipartite(self, V, edges):
        color = [-1] * V

        # Create adjacency list
        adj = [[] for _ in range(V)]
        for edge in edges:
            u, v = edge
            adj[u].append(v)
            adj[v].append(u)

        # Traverse all the nodes
        for i in range(V):
            # If not colored, start the traversal
            if color[i] == -1:
                # Return false if graph is not bipartite
                if not self.bfs(i, adj, color):
                    return False
        return True  # Each component is bipartite

# TC: O(V+E).
# SC: O(V).

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class Solution:
    """
    Steps:
    - Initialize a color array with all nodes initially uncolored represented by
      -1. Green and Yellow colors will be represented as integer value 0 and 1
      respectively.
    - Start the DFS traversal from the node and perform the following steps.
    - If a node is uncolored, color it with alternating colors.

    Related: Detect a cycle in an undirected graph.
    """

    # Function to perform DFS traversal and color
    # the nodes with alternate colors
    def dfs(self, node, col, color, adj):
        # Color the current node
        color[node] = col

        # Traverse adjacent nodes
        for it in adj[node]:
            # if uncolored
            if color[it] == -1:
                # Recursively color the nodes
                if not self.dfs(it, 1 - col, color, adj):
                    return False
            # if previously colored and have the same color
            elif color[it] == col:
                # Return false as it is not bipartite
                return False

        # Return true if all the nodes can be colored with alternate colors
        return True

    # Function to check if the given graph is bipartite
    def isBipartite(self, V, edges):
        # To store the color of nodes, where each node is uncolored initially
        color = [-1] * V

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for edge in edges:
            u, v = edge
            adj[u].append(v)
            adj[v].append(u)  # Undirected graph

        # Start traversal of connected components
        for i in range(V):
            if color[i] == -1:  # if a node is not colored
                # Start DFS traversal and color each node
                if not self.dfs(i, 0, color, adj):
                    # Return false if component is found not to be bipartite
                    return False

        # Return true if each component is bipartite
        return True

# TC: O(V+E).
# SC: O(V).
