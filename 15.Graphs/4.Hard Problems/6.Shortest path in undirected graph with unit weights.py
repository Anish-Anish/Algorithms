"""
Shortest path in undirected graph with unit weights

Given a Undirected Graph of N vertices from 0 to N-1 and M edges and a 2D
Integer array edges, where there is a edge from vertex edges[i][0] to vertex
edges[i][1] of unit weight.

Find the shortest path from the source to all other nodes in this graph. In this
problem statement, we have assumed the source vertex to be ‘0’. If a vertex is
unreachable from the source node, then return -1 for that vertex.

Example 1:
    Input: n = 9, m = 10, edges = [[0,1],[0,3],[3,4],[4,5],[5,
        6],[1,2],[2,6],[6,7],[7,8],[6,8]]
    Output: 0 1 2 1 2 3 3 4 4
    Explanation:
        The above output array shows the shortest path to all
        the nodes from the source vertex (0), Dist[0] = 0, Dist[1] = 1 , Dist[2]
        = 2 , …. Dist[8] = 4.Where Dist[node] is the shortest path between src
        and the node. For a node, if the value of Dist[node]= -1, then we
        conclude that the node is unreachable from the src node.

Example 2:
    Input: n = 8, m = 10, edges
        =[[1,0],[2,1],[0,3],[3,7],[3,4],[7,4],[7,6],[4,5],[4,6],[6,5]]
    Output: 0 1 2 1 2 3 3 2
    Explanation:
        The above output list shows the shortest path to all the nodes from the
        source vertex (0), Dist[0] = 0, Dist[1] = 1, Dist[2] = 2,.....Dist[7] =
        2.

Constraints:
    1<=n,m<=10^4
    0<=edges[i][j]<=n-1

Worked example:
    1. From 0 in path 0-1-2, find 1 at distance 1 and 2 at distance 2.
    2. An isolated vertex 3 stays unreachable, giving [0, 1, 2, -1].

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Graphs / Hard Problems
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Use BFS to find minimum edge counts.
# Pattern: With unit weights, BFS layers are shortest-path distances.


class Solution:
    """
    Steps:
    - Use an adjacency list to represent the graph. Create a distance array
      initialized to infinity for all nodes. Set the distance of the source node
      (0) to 0.
    - Perform BFS traversal starting from the source node (node 0). Use a queue
      to perform BFS from the source node.
    - For each node, update the distance of its adjacent nodes if a shorter path
      is found and push the node in the queue. Update distances to -1 for nodes
      that remain unreachable.

    Related: Shortest path in DAG.
    """

    # Function to perform BFS traversal
    def bfs(self, src, adj, dist):

        # Distance of source node from itself is zero
        dist[src] = 0

        # Queue to facilitate BFS traversal
        q = deque()

        # Adding source node to queue
        q.append(src)

        # Until the queue is empty
        while q:

            # Get the node from queue
            node = q.popleft()

            # Traverse all its neighbors
            for adjNode in adj[node]:

                # If a shorter distance is found
                if dist[node] + 1 < dist[adjNode]:

                    # Update the distance
                    dist[adjNode] = 1 + dist[node]

                    # Add the node to the queue
                    q.append(adjNode)

    # Function to get the shortest path
    # for every node from source node 0
    def shortestPath(self, edges, N, M):

        # To store the graph
        adj = [[] for _ in range(N)]

        # Add edges to the graph
        for edge in edges:
            u = edge[0] # first node
            v = edge[1] # second node

            # Add the edge
            adj[u].append(v)
            adj[v].append(u)

        # Distance array to store the shortest paths
        dist = [float('inf')] * N

        # Start the BFS traversal from source node
        self.bfs(0, adj, dist)

        # If a node is unreachable,
        # updating its distance to -1
        for i in range(N):
            if dist[i] == float('inf'):
                dist[i] = -1

        # Return the result
        return dist

# TC: O(N+M).
# SC: O(N+M).
