"""
Detect a cycle in a directed graph

Given a directed graph with V vertices labeled from 0 to V-1. The graph is
represented using an adjacency list where adj[i] lists all nodes connected to
node. Determine if the graph contains any cycles.

Example 1:
    Input: V = 6, adj= [ [1], [2, 5], [3], [4], [1], [ ] ]
    Diagram:
                                                        ─▶(2)
          (0)─────                             ─────────  ╱
                  ───────────           ───────           ╱
                             ────▶(1)───                 ╱
                               ╱╱╱  ↖                    ╱
                            ╱╱╱     ╲                   ╱
                          ╱╱         ╲                  ↙
                       ╱╱╱            ╲               (3)
                    ╱╱╱               ╲            ╱╱╱
                 ↙╱╱                   ╲        ╱╱╱
              (5)                       ╲     ╱╱
                                        ╲  ↙╱╱
                                        (4)
    Output: True
    Explanation: The graph contains a cycle: 1 -> 2 -> 3 -> 4 -> 1.

Example 2:
    Input: V = 4, adj= [[1,2], [2], [], [0,2]]
    Output: False
    Explanation: The graph does not contain a cycle.

Constraints:
    1 <= V <= 10^4
    adj.size() == V
    0 <= adj[i][j] < V
    1 <= sum(adj[i].size()) <= 10^4

Worked example:
    1. For 0 -> 1 -> 2 -> 0, a DFS reaches 0 again on its active path.
    2. Equivalently there is no zero-indegree starting vertex, so a cycle
       exists.

Source:
https://takeuforward.org/practice/dsa/detect-a-cycle-in-a-directed-graph
"""

from collections import deque

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class SolutionDFS:
    """
    Steps:
    - A helper function performs DFS, where during the traversal, the nodes are
      marked as visited and path visited.
    - During the traversal, the cycles are checked by detecting if a node is
      revisited in the current path. Unmarks the node in the path visited array
      after exploration.
    - Traverse all the components in the graph to detect the cycle. If any of
      the components contains a cycle, return true. Otherwise, if no cycle is
      detected, return false.

    Related: Topological sort or Kahn's algorithm.
    """

    # Function to perform DFS traversal
    def dfs(self, node, adj, visited, pathVisited):
        # Mark the node as path visited
        visited[node] = True

        # Mark the node as path visited
        pathVisited[node] = True

        # Traverse all the neighbors
        for it in adj[node]:

            # If the neighbor is already visited
            # in the path, a cycle is detected
            if pathVisited[it]:
                return True

            # Else if the node is unvisited,
            # perform DFS recursively from this node
            elif not visited[it]:

                # If cycle is detected, return true
                if self.dfs(it, adj, visited, pathVisited):
                    return True

        # Remove the node from path
        pathVisited[node] = False

        # Return false if no cycle is detected
        return False

    # Function to detect cycle in a directed graph.
    def isCyclic(self, V, adj):

        # Visited array
        visited = [False] * V

        # Array to mark nodes that are
        # visited in a particular path
        pathVisited = [False] * V

        # Traverse the graph
        for i in range(V):
            if not visited[i]:

                # If a cycle is found, return true
                if self.dfs(i, adj, visited, pathVisited):
                    return True

        # Return false if no cycle is
        # detected in any component
        return False

# TC: O(V+E).
# SC: O(V).

# =====================================================
# BFS:
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class Solution:
    """
    Steps:
    - A helper function is defined to get the topological sort for the given
      graph using Kahn's algorithm (BFS-based).
    - The topological ordering for the given directed graph is found using the
      helper function.
    - If the ordering contains all nodes, the directed graph is acyclic (DAG).
      Otherwise, it is cyclic.

    Related: Topological sort or Kahn's algorithm.
    """

    # Function to return the topological
    # sorting of given graph
    def topoSort(self, V, adj):
        # To store the result
        ans = []

        # To store the In-degrees of nodes
        inDegree = [0] * V

        # Calculating the In-degree of the given graph
        for i in range(V):
            for it in adj[i]:
                inDegree[it] += 1

        # Queue to facilitate BFS
        q = deque()

        # Add the nodes with no in-degree to queue
        for i in range(V):
            if inDegree[i] == 0:
                q.append(i)

        # Until the queue is empty
        while q:
            # Get the node
            node = q.popleft()

            # Add it to the answer
            ans.append(node)

            # Traverse the neighbours
            for it in adj[node]:
                # Decrement the in-degree
                inDegree[it] -= 1

                # Add the node to queue if
                # its in-degree becomes zero
                if inDegree[it] == 0:
                    q.append(it)

        # Return the result
        return ans

    # Function to detect cycle in a directed graph.
    def isCyclic(self, V, adj):
        # To store the topological ordering
        topo = self.topoSort(V, adj)

        # If topological sort doesn't include all
        # nodes, the graph is cyclic in nature
        if len(topo) < V:
            return True

        # Else the graph is acyclic
        return False

# TC: O(V+E).
# SC: O(V).
