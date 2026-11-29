"""
Topological sort or Kahn's algorithm

Given a Directed Acyclic Graph (DAG) with V vertices labeled from 0 to V-1.The
graph is represented using an adjacency list where adj[i] lists all nodes
connected to node. Find any Topological Sorting of that Graph.

In topological sorting, node u will always appear before node v if there is a
directed edge from node u towards node v(u -> v).

The function should return an array representing the topological order. The
output will be validated by our driver code, which checks the correctness of
your topological sort. It will print True if the order is valid, otherwise
False.

Example 1:
    Input: V = 6, adj= [[2,3],[3,1],[4,0],[4,1],[5,0],[5,2]]
    Diagram:
                                 ▶(0)◀
                              ───     ───
                         ─────           ─────
                      ───                     ───
                 ─────                           ─────
              ───                                     ───
          (5)─                                           ─(4)
           │                                               │
           │                                               │
           │                                               │
           │                                               │
           ▼                                               ▼
          (2)────────────────────▶(3)────────────────────▶(1)
    Output: [5, 4, 2, 3, 1, 0]
    Explanation: A graph may have multiple topological sortings.
        Node 5 must appear before 0 and 2
        Node 2 must appear before 3
        Node 3 must appear before 1
        Node 4 must appear before 0 and 1
        One valid topological order is: [5, 4, 2, 3, 1, 0]

Example 2:
    Input: V = 4, adj= [[1, 0], [2, 0], [3, 0]]
    Diagram:
                         ▶(0)◀
                      ───  ▲  ───
                 ─────     │     ─────
              ───          │          ───
          (1)─             │             ─(2)
                           │
                           │
                           │
                          (3)
    Output: [3, 2, 1, 0]
    Explanation: The necessary conditions for the ordering are:
        Nodes 1, 2, and 3 must all appear before 0.
        Their internal order doesn’t matter.
        One valid topological order is: [3, 2, 1, 0]

Constraints:
    1 <= V <= 10^4
    0 <= number of edges <= 10^4

Worked example:
    1. With edges 0 -> 2 and 1 -> 2, both 0 and 1 can be processed first.
    2. After both are processed, 2 is ready. One valid order is [0, 1, 2].

Source:
https://takeuforward.org/practice/dsa/topological-sort-or-kahns-algorithm
"""

from collections import deque

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class SolutionDFS:
    """
    Steps:
    - Prepare a list to store the topological order. Initialize a stack to keep
      track of the nodes in reverse order of their processing. Create a visited
      array to track which nodes have been visited.
    - Traverse all nodes in the graph. For each unvisited node, initiate a DFS
      traversal.
    - Once DFS is complete for all nodes, pop elements from the stack one by one
      and add them to the topological order list.

    Related: Bipartite graph.
    """

    # Function to perform DFS traversal
    def dfs(self, node, adj, vis, st):
        # Mark the node as visited
        vis[node] = 1

        # Traverse all the neighbors
        for it in adj[node]:

            # If not visited, recursively perform DFS.
            if vis[it] == 0:
                self.dfs(it, adj, vis, st)

        # Add the current node to stack
        # once all the nodes connected to it
        # have been processed
        st.append(node)

    # Function to return list containing
    # vertices in Topological order
    def topoSort(self, V, adj):
        # To store the result
        ans = []

        # Stack to store processed
        # nodes in reverse order
        st = []

        # Visited array
        vis = [0] * V

        # Traverse the graph
        for i in range(V):

            # Start DFS traversal for unvisited node
            if vis[i] == 0:
                self.dfs(i, adj, vis, st)

        # Until the stack is empty
        while st:

            # Add the top of stack to result
            ans.append(st.pop())

        # Return the result
        return ans

# TC: O(V+E).
# SC: O(V).

# =====================================================
# BFS (Kahn's Agorithm):
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class Solution:
    """
    Steps:
    - Initialize a queue and add all nodes with zero in-degree to it. These
      nodes have no dependencies and can be processed first.
    - Use a loop to process nodes from the queue until it is empty.
    - Remove a node from the front of the queue and add it to the topological
      order list.

    Related: Bipartite graph.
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

# TC: O(V+E).
# SC: O(V).
