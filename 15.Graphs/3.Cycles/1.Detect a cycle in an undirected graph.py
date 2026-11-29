"""
Detect a cycle in an undirected graph

Given an undirected graph with V vertices labeled from 0 to V-1. The graph is
represented using an adjacency list where adj[i] lists all nodes connected to
node. Determine if the graph contains any cycles.

Note: The graph does not contain any self-edges (edges where a vertex is
connected to itself).

Example 1:
    Input: V = 6, adj= [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]]
    Diagram:
                          (1)─────────────(2)
                        ╱╱  ╲                ╲╲
                     ╱╱╱     ╲╲                ╲╲╲
                  ╱╱╱          ╲                  ╲╲╲
               ╱╱╱              ╲╲                   ╲╲╲
             ╱╱                   ╲                     ╲╲
          (0)                      ╲                      (5)
             ╲╲                     ╲                   ╱╱
               ╲╲╲                   ╲╲              ╱╱╱
                  ╲╲╲                  ╲          ╱╱╱
                     ╲╲╲                ╲╲     ╱╱╱
                        ╲╲                ╲  ╱╱
                          (3)─────────────(4)
    Output: True
    Explanation: The graph contains a cycle: 0 ->1 -> 2 -> 5 -> 4 -> 1.

Example 2:
    Input: V = 4, adj= [[1, 2], [0], [0, 3], [2]]
    Diagram:
                         ─(1)
                      ───
                 ─────
              ───
          (0)─                           ─(3)
              ───                     ───
                 ─────           ─────
                      ───     ───
                         ─(2)─
    Output: False
    Explanation: The graph does not contain any cycles.

Constraints:
    E=number of edges
    1 <= V, E <= 10^4

Worked example:
    1. Follow 0-1-2 in the triangle 0-1-2-0.
    2. At vertex 2, the edge to seen vertex 0 is not its parent edge, so a cycle
       exists.

Source:
https://takeuforward.org/practice/dsa/detect-a-cycle-in-an-undirected-graph
"""

from collections import deque

# =====================================================
# BFS:
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class SolutionBFS:
    """
    Steps:
    - A helper function performs BFS to detect cycles, using a queue to track
      nodes and their parents. For each unvisited node, initialize the queue
      with the node and mark it as visited.
    - While the queue is not empty, process each node's neighbors.
    - If a neighbor is unvisited, mark it visited and enqueue it.

    Related: Bipartite graph.
    """

    # Function to perform BFS traversal
    def bfs(self, i, adj, visited):
        # Queue to store (node, parent)
        q = deque()

        # Push initial node in queue
        # with no one as parent
        q.append((i, -1))

        # Mark the node as visited
        visited[i] = True

        # Until the queue is empty
        while q:
            # Get the node and its parent
            node, parent = q.popleft()

            # Traverse all the neighbors
            for it in adj[node]:
                # If not visited
                if not visited[it]:
                    # Mark the node as visited
                    visited[it] = True

                    # Push the new node in queue
                    # with curr node as parent
                    q.append((it, node))

                # Else if it is visited with some
                # different parent a cycle is detected
                elif it != parent:
                    return True
        return False

    # Function to detect cycle in an undirected graph.
    def isCycle(self, V, adj):
        visited = [False] * V
        ans = False

        # Start Traversal from every unvisited node
        for i in range(V):
            if not visited[i]:
                # Start BFS traversal and update result
                ans = self.bfs(i, adj, visited)

                # Break if a cycle is detected
                if ans:
                    break
        return ans

# TC: O(V + E).
# SC: O(V).

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class Solution:
    """
    Steps:
    - A helper function performs DFS to detect cycles, keeping track of nodes
      and their parents. For each unvisited node, initialize the mark the node
      as visited.
    - Traverse the neighbors of the node.
    - If a neighbor is unvisited, mark it visited and recursively perform DFS
      from it.

    Related: Bipartite graph.
    """

    # Function to perform DFS traversal
    def dfs(self, i, adj, visited, prev):
        # Mark the node as visited
        visited[i] = True

        # Traverse all the neighbors
        for node in adj[i]:

            # If not visited
            if not visited[node]:

                # Recursively perform DFS, and
                # return true if cycle is found
                if self.dfs(node, adj, visited, i):
                    return True

            # Else if it is visited with some
            # different parent a cycle is detected
            elif node != prev:
                return True

        # Return false if no cycle is detected
        return False

    # Function to detect cycle in an undirected graph.
    def isCycle(self, V, adj):
        # Visited array
        visited = [False] * V

        # Start Traversal from every unvisited node
        for i in range(V):
            if not visited[i]:

                # Start DFS traversal, and
                # return true if cycle is found
                if self.dfs(i, adj, visited, -1):
                    return True

        # Return false if no cycle is detected
        return False

# TC: O(V + E).
# SC: O(V).
