"""
Shortest path in DAG

Given a Directed Acyclic Graph of N vertices from 0 to N-1 and M edges and a 2D
Integer array edges, where there is a directed edge from vertex edge[i][0] to
vertex edge[i][1] with a distance of edge[i][2] for all i.

Find the shortest path from source vertex to all the vertices and if it is
impossible to reach any vertex, then return -1 for that vertex. The source
vertex is assumed to be 0.

Example 1:
    Input: N = 4, M = 2 edge = [[0,1,2],[0,2,1]]
    Diagram:
                      (0)
                 1 ╱╱╱   ╲╲╲ 2
                ╱╱╱         ╲╲╲
             ↙╱╱               ╲╲↘
          (2)                     (1)

                      (3)
    Output: 0 2 1 -1
    Explanation:
        Shortest path from 0 to 1 is 0->1 with edge weight 2.
        Shortest path from 0 to 2 is 0->2 with edge weight 1.
        There is no way we can reach 3, so it's -1 for 3.

Example 2:
    Input: N = 6, M = 7 edge =
        [[0,1,2],[0,4,1],[4,5,4],[4,2,2],[1,2,3],[2,3,6],[5,3,1]]
    Output: 0 2 3 6 1 5
    Explanation:
        Shortest path from 0 to 1 is 0->1 with edge weight 2.
        Shortest path from 0 to 2 is 0->4->2 with edge weight 1+2=3.
        Shortest path from 0 to 3 is 0->4->5->3 with edge weight 1+4+1=6.
        Shortest path from 0 to 4 is 0->4 with edge weight 1.
        Shortest path from 0 to 5 is 0->4->5 with edge weight 1+4=5.

Constraints:
    1 <= N,M <= 5*10^4
    0 <= edge[i][0],edge[i][1] < N-1
    1 <= edge[i][2] < 10^4

Worked example:
    1. For 0 -> 1 with weight 2, 0 -> 2 with weight 7, and 1 -> 2 with weight 3,
       start at 0.
    2. Relax through 1 to improve distance to 2 from 7 to 5.

Source:
https://takeuforward.org/practice/dsa/shortest-path-in-dag
"""

from collections import defaultdict
from typing import List

# =====================================================
# Solution:
# Approach: Relax weighted edges in topological order.
# Pattern: A DAG orders each vertex after all its possible predecessors.


class Solution:
    """
    Steps:
    - The graph is represented using an adjacency list where each node points to
      its neighboring nodes along with the edge weights.
    - Perform a Depth First Search (DFS) to obtain a topological order of the
      nodes, ensuring each node is processed before its successors.
    - Initialize a distance array with a high value (indicating infinity) for
      all nodes except the source node (Node 0), which is explicitly set to 0.

    Related: Alien Dictionary.
    """

    # Function to perform DFS traversal
    def topoSort(self, node, adj, vis, st):
        # Mark the node as visited
        vis[node] = True

        # Traverse all the neighbors
        for v, _ in adj[node]:

            # If not visited, recursively perform DFS
            if not vis[v]:
                self.topoSort(v, adj, vis, st)

        # Add the current node to stack
        # once all the nodes connected to it
        # have been processed
        st.append(node)

    # Function to get the shortest path
    # for every node from source node 0
    def shortestPath(self, N, M, edges):

        # To store the graph
        adj = defaultdict(list)

        # Add edges to the graph
        for u, v, wt in edges:
            # Add the weighted edge
            adj[u].append((v, wt))

        # Visited array
        vis = [False] * N

        # Stack to facilitate topological
        # sorting using DFS traversal
        st = []

        # Get the topological ordering
        for i in range(N):
            if not vis[i]:
                self.topoSort(i, adj, vis, st)

        # Distance array to store the shortest paths
        dist = [1e9] * N

        # Distance of source node to itself is zero
        dist[0] = 0

        # Until the stack is not empty
        while st:

            # Get the node from top of stack
            node = st.pop()

            # Update the distances of adjacent nodes
            for v, wt in adj[node]:
                # Relaxing the edge, i.e., if a
                # shorter path is found, update its
                # distance to new shorter distance
                if dist[node] != 1e9 and dist[node] + wt < dist[v]:
                    dist[v] = wt + dist[node]

        # If a node is unreachable,
        # updating its distance to -1
        for i in range(N):
            if dist[i] == 1e9:
                dist[i] = -1

        # Return the result
        return dist

# TC: O(N+M).
# SC: O(N+M).
