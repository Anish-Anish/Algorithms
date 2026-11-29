"""
Find eventual safe states

Given a directed graph with V vertices labeled from 0 to V-1. The graph is
represented using an adjacency list where adj[i] lists all nodes adjacent to
node i, meaning there is an edge from node i to each node in adj[i]. A node is a
terminal node if there are no outgoing edges. A node is a safe node if every
possible path starting from that node leads to a terminal node. Return an array
containing all the safe nodes of the graph in ascending order.

Example 1:
    Input: V = 7, adj= [[1,2], [2,3], [5], [0], [5], [], []]
    Diagram:
          (0)◀───────────────────────┼(1)
           │  ────               ────  │
           │      ─────     ─────      │
           │           ─────           │
           │      ─────     ─────      │
           ▼  ────               ────  ▼
          (2)◀                       ─(3)                         (6)
           │
           │
           │
           │
           │
           ▼
          (5)◀────────────────────────(4)
    Output: [2, 4, 5, 6]
    Explanation:
        From node 0: two paths are there 0->2->5 and 0->1->3->0.
        The second path does not end at a terminal node. So it is not
        a safe node.
        From node 1: two paths exist: 1->3->0->1 and 1->2->5.
        But the first one does not end at a terminal node. So it is not a safe
        node.
        From node 2: only one path: 2->5 and 5 is a terminal node.
        So it is a safe node.
        From node 3: two paths: 3->0->1->3 and 3->0->2->5
        but the first path does not end at a terminal node.
        So it is not a safe node.
        From node 4: Only one path: 4->5 and 5 is a terminal node.
        So it is also a safe node.
        From node 5: It is a terminal node.
        So it is a safe node as well.
        From node 6: It is a terminal node.
        So it is a safe node as well.

Example 2:
    Input: V = 4, adj= [[1], [2], [0,3], []]
    Diagram:
          (0)─────────────────▶(1)
            ↖╲                 ╱
              ╲              ╱╱
               ╲            ╱
                ╲╲         ╱
                  ╲       ╱
                   ╲    ╱╱
                    ╲╲ ↙         ────────▶(3)
                     (2)─────────
    Output: [3]
    Explanation: Node 3 itself is a terminal node and it is a safe node as well.
        But all the paths from other nodes do not lead to a terminal node.So
        they are excluded from the answer.

Constraints:
    V == adj.length
    1 <= V <= 10^4
    0 <= adj[i].length <= n
    0 <= adj[i][j] <= n - 1
    adj[i] is sorted in a strictly increasing order.
    The graph may contain self-loops.
    The number of edges in the graph will be in the range [1, 4 * 10^4].

Worked example:
    1. With 0 -> 1, 1 -> 2, 2 -> 1, and isolated 3, the first three vertices
       reach a cycle.
    2. Only terminal vertex 3 is safe.

Source:
https://takeuforward.org/practice/dsa/find-eventual-safe-states
"""

from typing import List
from collections import deque

V = 7

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class SolutionDFS:
    """
    Steps:
    - Initialize three arrays to keep track of visited nodes, nodes in the
      current traversal path, and nodes identified as safe. Each node starts as
      unvisited and is considered potentially unsafe until proven otherwise.
    - Perform a DFS from each node that has not been visited yet. During the DFS
      traversal, mark the current node as visited and add it to the current
      path. Assume the current node is unsafe initially.
    - For each adjacent node of the current node.

    Related: Course Schedule I.
    """

    # Function to perform DFS traversal
    # while checking for safe nodes
    def dfsCheck(self, node: int, adj: List[List[int]],
                 vis: List[bool],
                 pathVis: List[bool],
                 check: List[bool]) -> bool:

        # Mark the node as visited
        vis[node] = True

        # Add the node to current path
        pathVis[node] = True

        # Mark the node as potentially unsafe
        check[node] = False

        # Traverse for adjacent nodes
        for it in adj[node]:

            # When the node is not visited
            if not vis[it]:

                # Perform DFS recursively and if
                # a cycle is found, return false
                if self.dfsCheck(it, adj, vis, pathVis, check):

                    # Return true since a
                    # cycle was detected
                    return True

            # Else if the node has been previously
            # visited in the same path
            elif pathVis[it]:

                # Return true since a
                # cycle was detected
                return True

        # If the current node neither exist
        # in a cycle nor points to a cycle,
        # it can be marked as a safe node
        check[node] = True

        # Remove the node from the current path
        pathVis[node] = False

        # Return false since no cycle was found
        return False

    # Function to get the eventually safe nodes
    def eventualSafeNodes(self, V, adj):

        # Visited array
        vis = [False] * V

        # Path Visited array
        pathVis = [False] * V

        # To keep a check of safe nodes
        check = [False] * V

        # Traverse the graph and
        # check for safe nodes
        for i in range(V):
            if not vis[i]:

                # Start DFS traversal
                self.dfsCheck(i, adj, vis, pathVis, check)

        # To store the result
        ans = []

        # Add the safe nodes to the result
        for i in range(V):
            if check[i]:
                ans.append(i)

        # Return the result
        return ans

# TC: O(V+E).
# SC: O(V).

# =====================================================
# BFS:
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class Solution:
    """
    Steps:
    - Reverse the edges of the graph reversing the graph.
    - Find the topological sort of the reversed graph which will exclude
      automatically the unsafe nodes.
    - Sort the ordering returned by topological sort to obtain the eventually
      safe nodes in a sorted fashion.

    Related: Course Schedule I.
    """

    # Function to return the topological
    # sorting of given graph
    def topoSort(self, V, adj):

        # To store the In-degrees of nodes
        inDegree = [0] * V

        # Update the in-degrees of nodes
        for i in range(V):

            for it in adj[i]:
                # Update the in-degree
                inDegree[it] += 1

        # To store the result
        ans = []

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

    # Function to get the
    # eventually safe nodes
    def eventualSafeNodes(self, V, adj):

        # To store the reverse graph
        adjRev = [[] for _ in range(V)]

        # Reversing the edges
        for i in range(V):

            # i -> it, it-> i
            for it in adj[i]:

                # Add the edge to reversed graph
                adjRev[it].append(i)

        # Return the topological
        # sort of the given graph
        result = self.topoSort(V, adjRev)

        # Sort the result
        result.sort()

        # Return the result
        return result

# TC: O(V+E).
# SC: O(V+E).
