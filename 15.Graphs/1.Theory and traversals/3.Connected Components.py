"""
Connected Components

Given a undirected Graph consisting of V vertices numbered from 0 to V-1 and E
edges. The ith edge is represented by [ai,bi], denoting a edge between vertex ai
and bi. We say two vertices u and v belong to a same component if there is a
path from u to v or v to u. Find the number of connected components in the
graph.

A connected component is a subgraph of a graph in which there exists a path
between any two vertices, and no vertex of the subgraph shares an edge with a
vertex outside of the subgraph.

Example 1:
    Input: V=4, edges=[[0,1],[1,2]]
    Diagram:
                     ─(1)
                  ───    ─────
             ─────            ───
          (2)                    ─(0)


                        (3)
    Output: 2
    Explanation: Vertices {0,1,2} forms the first component and vertex 3 forms
        the second component.

Example 2:
    Input: V = 7, edges = [[0, 1], [1, 2], [2, 3], [4, 5]]
    Output: 3
    Explanation:
        The edges [0, 1], [1, 2], [2, 3] form a connected component with
        vertices {0, 1, 2, 3}.
        The edge [4, 5] forms another connected component with vertices {4, 5}.
        Therefore, the graph has 3 connected components: {0, 1, 2, 3}, {4, 5},
        and the isolated vertices {6} (vertices 6 and any other unconnected
        vertices).

Constraints:
    1 <= V, edges.length <= 10^4
    0 <= edges[i][0], edges[i][1] <= V-1
    All edges are unique

Worked example:
    1. With edges 0-1 and 2-3, a search from 0 marks the first pair.
    2. A second search from 2 marks the other pair, so there are two components.

Source:
https://takeuforward.org/practice/dsa/connected-components
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Start a search from each unvisited vertex.
# Pattern: One search marks exactly its start vertex's connected component.


class Solution:
    """
    Steps:
    - Convert the given adjacency matrix to adjacency list for easy traversal.
    - Initialise a visited array to mark the nodes that as visited and a counter
      to count the number of components found.
    - Every time a new node is visited, a new component is founds so increment
      the counter and traverse all the nodes connected to current node.

    Related: Traversal Techniques.
    """

    # Function for BFS traversal
    def bfs(self, node, adjLs, vis):

        # Mark the node as visited
        vis[node] = 1

        # Queue required for BFS traversal
        q = deque()

        # To start traversal from node
        q.append(node)

        # Keep on traversing till
        # the queue is not empty
        while q:
            # Get the node
            i = q.popleft()

            # Traverse its unvisited neighbours
            for adjNodes in adjLs[i]:

                if vis[adjNodes] != 1:

                    # Mark the node as visited
                    vis[adjNodes] = 1

                    # Add the node to queue
                    q.append(adjNodes)

    # Function for DFS traversal
    def dfs(self, node, adjLs, vis):

        # Mark the node as visited
        vis[node] = 1

        # Traverse its unvisited neighbours
        for it in adjLs[node]:

            if not vis[it]:
                # Recursively perform DFS
                self.dfs(it, adjLs, vis)

    # Function call to find the number of
    # connected components in the given graph
    def findNumberOfComponent(self, V, edges):
        E = len(edges)

        # To store adjacency list
        adjLs = [[] for _ in range(V)]

        # Add edges to adjacency list
        for i in range(E):
            adjLs[edges[i][0]].append(edges[i][1])
            adjLs[edges[i][1]].append(edges[i][0])

        # Visited array
        vis = [0] * V

        # Variable to store number of components
        cnt = 0

        # Start Traversal
        for i in range(V):
            # If the node is not visited
            if not vis[i]:
                # Increment counter
                cnt += 1

                # Start traversal from current
                # node using any traversal
                self.bfs(i, adjLs, vis)
                # self.dfs(i, adjLs, vis)

        # Return the count
        return cnt

# TC: O(V + E).
# SC: O(V + E).
