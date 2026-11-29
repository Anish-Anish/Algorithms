"""
Dijkstra's algorithm

Given a weighted, undirected graph of V vertices, numbered from 0 to V-1, and an
2D vector/array which represents the edges:

Each entry in edges[i] is of the form [u, v, weight], where:

u, v → represents the vertex having undirected edge between them

weight → the weight of the edge between u and v

Given a source node S. Find the shortest distance of all the vertex from the
source vertex S. Return a list of integers denoting shortest distance between
each node and source vertex S. If a vertex is not reachable from source then its
distance will be 10^9.

Example 1:
    Input: V = 2, edges = [[0,1,9]] , S=0
    Diagram:
        0 --9-- 1
    Output: [0, 9]
    Explanation:
        The shortest distance from node 0(source) to node 0 is 0 and the
        shortest distance from node 0 to node 1 is 9.

Example 2:
    Input: V = 3, edges = [[0, 1, 1], [0, 2, 6], [1, 2, 3]] , S=2
    Diagram:
        0 --1-- 1
        0 --6-- 2
        1 --3-- 2
    Output: [4, 3, 0]
    Explanation:
        For node 0, the shortest path is 2->1->0 (distance=4)
        For node 1, the shortest path is 2->1 (distance=3)

Constraints:
    1 <= V <= 10000
    0 <= edges[i][j] <= 10000
    1 <= edges.size() <= [ (V*(V - 1)) / 2 ]
    0 <= S < V

Worked example:
    1. From 0, edges to 1 and 2 cost 2 and 7. Then 1 -> 2 costs 3.
    2. After visiting 1, reduce distance to 2 from 7 to 5.

Source:
https://takeuforward.org/practice/dsa/dijkstra's-algorithm
"""

import heapq

# =====================================================
# Using Min-Heap:
# Approach: Relax nonnegative weighted edges in increasing distance order.
# Pattern: The smallest unsettled distance can be finalized first.


class SolutionUsingMinHeap:
    """
    Steps:
    - Use a priority queue to process nodes by their shortest known distance.
    - Initialize an array to store shortest distances, with the source node set
      to 0 and all others to infinity.
    - Add the source node to the priority queue with a distance of 0.

    Related: Print Shortest Path.
    """

    # Function to find the shortest distance of all
    # the vertices from the source vertex S.
    def dijkstra(self, V, edges, S):

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for u, v, wt in edges:
            adj[u].append((v, wt))
            adj[v].append((u, wt))  # assuming undirected graph

        # Priority queue
        pq = []

        # Distance array
        dist = [int(1e9)] * V

        # Distance of source node from itself is 0
        dist[S] = 0

        # Add the source node to the priority queue
        heapq.heappush(pq, (0, S))

        # Until the priority queue is empty
        while pq:

            # Get the tentative distance
            dis, node = heapq.heappop(pq)

            # Traverse all its neighbors
            for adjNode, edgeWt in adj[node]:

                # If the tentative distance to reach adjacent node
                # is smaller than the known distance
                if dis + edgeWt < dist[adjNode]:

                    # Update the known distance
                    dist[adjNode] = dis + edgeWt

                    # Push the new pair in priority queue
                    heapq.heappush(pq, (dist[adjNode], adjNode))

        # Return the result
        return dist

# TC: O((V+E)*logV).
# SC: O(V).

# =====================================================
# Using Set:
# Approach: Relax nonnegative weighted edges in increasing distance order.
# Pattern: The smallest unsettled distance can be finalized first.


class Solution:
    """
    Steps:
    - Use a priority queue to process nodes by their shortest known distance.
    - Initialize an array to store shortest distances, with the source node set
      to 0 and all others to infinity.
    - Add the source node to the priority queue with a distance of 0.

    Related: Print Shortest Path.
    """

    # Function to find the shortest distance of all
    # the vertices from the source vertex S.
    def dijkstra(self, V, edges, S):

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for u, v, wt in edges:
            adj[u].append((v, wt))
            adj[v].append((u, wt))  # assuming undirected graph

        # Priority queue
        pq = []

        # Distance array
        dist = [int(1e9)] * V

        # Distance of source node from itself is 0
        dist[S] = 0

        # Add the source node to the priority queue
        heapq.heappush(pq, (0, S))

        # Until the priority queue is empty
        while pq:

            # Get the tentative distance
            dis, node = heapq.heappop(pq)

            # Traverse all its neighbors
            for adjNode, edgeWt in adj[node]:

                # If the tentative distance to reach adjacent node
                # is smaller than the known distance
                if dis + edgeWt < dist[adjNode]:

                    # Update the known distance
                    dist[adjNode] = dis + edgeWt

                    # Push the new pair in priority queue
                    heapq.heappush(pq, (dist[adjNode], adjNode))

        # Return the result
        return dist

# TC: O((V+E)*logV).
# SC: O(V).
