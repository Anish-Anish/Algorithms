"""
Find the MST weight

You are given a weighted, undirected, and connected graph with V vertices
numbered from 0 to V-1.

The graph is provided in the form of an adjacency list, where each entry adj[u]
contains a list of pairs [v, w], representing an edge between vertex u and
vertex v with weight w.

Find the sum of the weights of the edges in the Minimum Spanning Tree (MST) of
the graph.

A minimum spanning tree (MST) or minimum weight spanning tree is a subset of the
edges of a connected, edge-weighted undirected graph that connects all the
vertices together, without any cycles and with the minimum possible total edge
weight.

Note : The input to the function in code editor is giving in form of adjacency
list.

Example 1:
    Input: V = 4, adj = [[[1, 1], [3, 4]], [[0, 1], [2, 2]], [[1, 2], [3, 3]],
        [[0, 4], [2, 3]]]
    Diagram:
                         ─(0)─
                   1  ───     ───  4
                 ─────           ─────
              ───                     ───
          (1)─                           ─(3)
              ───  2               3  ───
                 ─────           ─────
                      ───     ───
                         ─(2)─
    Output: 6
    Explanation:
        Edges included in the MST:
        From node 0 → [1, 1] (weight 1)
        From node 1 → [2, 2] (weight 2)
        From node 2 → [3, 3] (weight 3)
        The total MST weight is 1 + 2 + 3 = 6.
        These edges connect all vertices (0, 1, 2, 3) with minimum cost.

Example 2:
    Input: V = 3, adj = [[[1, 5], [2, 15]], [[0, 5], [2, 10]], [[0, 15], [1,
        10]]]
    Diagram:
                      (0)
                     ╱   ╲
                 5╱╱╱     ╲╲╲15
                 ╱           ╲
              ╱╱╱             ╲╲╲
             ╱         10        ╲
          (1)─────────────────────(2)
    Output: 15
    Explanation:
        Edges included in the MST:
        From node 0 → [1, 5] (weight 5)
        From node 1 → [2, 10] (weight 10)
        The total weight of the MST is 5+10 = 15

Constraints:
    2 <= V <= 10^3
    V-1 <= E <= 10^4
    1 <= w <= 10^5

Worked example:
    1. In a triangle whose three edge weights are 1, 2, and 5, choose weights 1
       and 2.
    2. They connect all vertices without a cycle for total weight 3.

Source:
https://takeuforward.org/practice/dsa/find-the-mst-weight
"""

import heapq

class DisjointSet:
    # To store the ranks, parents and sizes
    # of different set of vertices
    def __init__(self, n):
        self.rank = [0] * (n + 1)
        self.parent = list(range(n + 1))
        self.size = [1] * (n + 1)

    # Function to find ultimate parent
    def findUPar(self, node):
        if node == self.parent[node]:
            return node
        self.parent[node] = self.findUPar(self.parent[node])
        return self.parent[node]

    # Function to implement union by rank
    def unionByRank(self, u, v):
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)
        if ulp_u == ulp_v:
            return
        if self.rank[ulp_u] < self.rank[ulp_v]:
            self.parent[ulp_u] = ulp_v
        elif self.rank[ulp_v] < self.rank[ulp_u]:
            self.parent[ulp_v] = ulp_u
        else:
            self.parent[ulp_v] = ulp_u
            self.rank[ulp_u] += 1

    # Function to implement union by size
    def unionBySize(self, u, v):
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)
        if ulp_u == ulp_v:
            return
        if self.size[ulp_u] < self.size[ulp_v]:
            self.parent[ulp_u] = ulp_v
            self.size[ulp_v] += self.size[ulp_u]
        else:
            self.parent[ulp_v] = ulp_u
            self.size[ulp_u] += self.size[ulp_v]

# =====================================================
# Prim's Algorithm:
# Approach: Grow a minimum spanning tree using low-cost safe edges.
# Pattern: A minimum edge crossing a component boundary can extend the tree.


class SolutionPrimsAlgorithm:
    """
    Steps:
    - A minimum priority queue (min-heap) is used to keep track of the edges
      based on their weights. A visited array is used to mark nodes that have
      been included in the MST.
    - An arbitrary initial node is pushed into the priority queue with an edge
      weight of 0. While the priority queue is not empty, extract the edge with
      the minimum weight.
    - If the node connected by this edge is already visited, skip it. Otherwise,
      mark the node as visited and add the edge weight to the MST sum.

    Related: Disjoint Set.
    """

    # Function to get the sum of weights of edges in MST
    def spanningTree(self, V, adj):

        # Min-Heap to store pair of {edgeWt, node}
        pq = []

        # Visited array
        visited = [0] * V

        # Push any arbitrary initial node
        heapq.heappush(pq, (0, 0))

        # To store the weight of MST
        sum = 0

        # Until the priority queue is not empty
        while pq:

            # Get the pair with minimum edge
            wt, node = heapq.heappop(pq)

            # If the node is already visited,
            # skip the iteration
            if visited[node] == 1:
                continue

            # Otherwise, mark the node as visited
            visited[node] = 1

            # Update the weight of MST
            sum += wt

            # Traverse all the edges of the node
            for it in adj[node]:

                # Get the adjacent node
                adjNode = it[0]

                # Get the edge weight
                edgeWt = it[1]

                # Add the pair to min-heap if
                # the node is not visited already
                if visited[adjNode] == 0:
                    heapq.heappush(pq, (edgeWt, adjNode))

        # Return the weight of MST
        return sum

# TC: O(ElogE).
# SC: O(E + V).

# =====================================================
# Kruskal's Algorithm:
# Approach: Grow a minimum spanning tree using low-cost safe edges.
# Pattern: A minimum edge crossing a component boundary can extend the tree.


class Solution:
    """
    Steps:
    - Collect all edges of the graph from the adjacency list. For every vertex,
      read its neighbors and record each edge as a combination of its weight and
      the two endpoints.
    - Sort all collected edges in non-decreasing order of their weights. This
      ensures that the cheapest edges are considered first.
    - Initialize a Disjoint Set Union (DSU) structure for all vertices. Each
      vertex initially belongs to its own individual group.

    Related: Disjoint Set.
    """

    # Function to get the sum of weights of edges in MST
    def spanningTree(self, V, adj):

        # To store the edges
        edges = []

        # Getting all edges from adjacency list
        for i in range(V):
            for it in adj[i]:
                v = it[0] # Node v
                wt = it[1] # edge weight
                u = i # Node u
                edges.append((wt, u, v))

        # Creating a disjoint set of V vertices
        ds = DisjointSet(V)

        # Sorting the edges based on their weights
        edges.sort()

        # To store the sum of edges in MST
        sum = 0

        # Iterate on the edges
        for wt, u, v in edges:
            # Join the nodes if not in the same set
            if ds.findUPar(u) != ds.findUPar(v):

                # Update the sum of edges in MST
                sum += wt

                # Unite the nodes
                ds.unionBySize(u, v)

        # Return the computed sum
        return sum

# TC: O(E log E).
# SC: O(V + E).
