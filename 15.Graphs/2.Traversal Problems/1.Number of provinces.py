"""
Number of provinces

Given an undirected graph with V vertices. Two vertices u and v belong to a
single province if there is a path from u to v or v to u. Find the number of
provinces. The graph is given as an n x n matrix adj where adj[i][j] = 1 if the
ith city and the jth city are directly connected, and adj[i][j] = 0 otherwise.

A province is a group of directly or indirectly connected cities and no other
cities outside of the group.

Example 1:
    Input: adj=[ [1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1] ]
    Diagram:
               (1)                   (2)
               ╱                       ╲
               ╱                       ╲
              ╱                         ╲
              ╱                         ╲
             ╱                           ╲
            ╱                             ╲
            ╱                             ╲
          (4)                             (3)
    Output: 2
    Explanation: In this graph, there are two provinces: [1, 4] and [2, 3]. City
        1 and city 4 have a path between them, and city 2 and city 3 also have a
        path between them. There is no path between any city in province 1 and
        any city in province 2.

Example 2:
    Input: adj= [ [1, 0, 1], [0, 1, 0], [1, 0, 1] ]
    Output: 2
    Explanation: The graph clearly has 2 Provinces [1,3] and [2]. As city 1 and
        city 3 has a path between them they belong to a single province. City 2
        has no path to city 1 or city 3 hence it belongs to another province.

Constraints:
    1 <= V <= 300
    V == adj.length
    V == adj[i].length
    adj[i][j] is 1 or 0.
    adj[i][i] == 1
    a[i][j] == adj[j][i]

Worked example:
    1. Cities 0 and 1 know each other, and city 2 is isolated.
    2. The first search covers 0 and 1, and the second covers 2. Return 2.

Source:
https://takeuforward.org/practice/dsa/number-of-provinces
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Count separate traversals in the city adjacency matrix.
# Pattern: Indirect links belong to the same province as direct links.


class Solution:
    """
    Steps:
    - Convert the given adjacency matrix to adjacency list for easy traversal.
    - Initialise a visited array to mark the nodes that as visited and a counter
      to count the number of provinces found.
    - Every time a new node is visited, a new province is founds so increment
      the counter and traverse all the nodes connected to current node.

    Related: Number of islands.
    """

    # Function for BFS traversal
    def bfs(self, node, adj, vis):

        # Mark the node as visited
        vis[node] = 1

        # Queue required for BFS traversal
        q = deque()

        # Start traversal from the current node
        q.append(node)

        # Keep traversing until the queue is empty
        while q:

            # Get the current node
            curr = q.popleft()

            # Traverse all possible neighbours
            for adjNode in range(len(adj)):

                # If there is an edge and the node is unvisited
                if adj[curr][adjNode] == 1 and not vis[adjNode]:

                    # Mark the node as visited
                    vis[adjNode] = 1

                    # Add the node to the queue
                    q.append(adjNode)

    # Function for DFS traversal
    def dfs(self, node, adj, vis):

        # Mark the node as visited
        vis[node] = 1

        # Traverse all possible neighbours
        for adjNode in range(len(adj)):

            # If there is an edge and the node is unvisited
            if adj[node][adjNode] == 1 and not vis[adjNode]:

                # Recursively perform DFS
                self.dfs(adjNode, adj, vis)

    # Function to find the number of provinces
    def numProvinces(self, adj):

        # Number of nodes
        V = len(adj)

        # Visited array
        vis = [0] * V

        # Variable to store number of provinces
        cnt = 0

        # Start traversal from every unvisited node
        for i in range(V):

            # If the node is not visited
            if not vis[i]:

                # Found a new province
                cnt += 1

                # Start BFS traversal
                self.bfs(i, adj, vis)

                # Or use DFS
                # self.dfs(i, adj, vis)

        # Return the count
        return cnt

# TC: O(V^2).
# SC: O(V).
