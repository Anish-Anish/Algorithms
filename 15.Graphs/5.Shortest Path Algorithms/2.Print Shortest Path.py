"""
Print Shortest Path

Given a weighted undirected graph having n vertices numbered from 1 to n and m
edges describing there are edges, where edges[i]=[a_i,b_i,w_i], representing an
edge from vertex a_i to b_i with weight w_i.

Find the shortest path between the vertex 1 and the vertex n and if path does
not exist then return a list consisting of only -1.

If there exists a path, then return a list whose first element is the weight of
the path and the remaining elements represent the shortest path from vertex 1 to
vertex n.

Note: On IDE only the total sum of weights will be shown as output. As there
might be more than one path (The path will be validated through driver code and
If wrong then output shown will be -2.).

Example 1:
    Input: n = 5, m= 6, edges = [[1,2,2], [2,5,5], [2,3,4],
        [1,4,1],[4,3,3],[3,5,1]]
    Diagram:
          (1)─────────────────────────────────────(4)
           │                   1                   │
           │                                       │
           │                                       │
           │                   4                   │
          (2)─────────────────────────────────────(3)
              ───    5                   1    ───
                 ─────                   ─────
                      ───             ───
                         ─────   ─────
                              (5)
    Output: 5 1 4 3 5
    Explanation: The source vertex is 1. Hence, the shortest distance path of
        node 5 from the source will be 1->4->3->5 as this is the path with a
        minimum sum of edge weights from source to destination.

Example 2:
    Input: n = 4, m = 4, edges = [[1,2,2], [2,3,4], [1,4,1],[4,3,3]]
    Diagram:
          (2)─────────────────────────────(3)
           │               4               │
           │                               │
           │                               │
           │                               │
           │                               │
           │                               │
           │               1               │
          (1)─────────────────────────────(4)
    Output: 1 1 4
    Explanation: The source vertex is 1. Hence, the shortest distance path of
        node 4 from the source will be 1->4 as this is the path with the minimum
        sum of edge weights from source to destination.

Constraints:
    2 <= n <= 10^4
    0 <= m <= 2*10^4
    1 <= a, b <= n
    1 <= w <= 10^5

Worked example:
    1. From 1 to 3, the direct edge costs 7. Edges 1-2 and 2-3 cost 2 and 3.
    2. The cheaper route is 1 -> 2 -> 3 with total cost 5.

Source:
https://takeuforward.org/practice/dsa/print-shortest-path-
"""

import heapq

# =====================================================
# Solution:
# Approach: Store predecessor pointers when a shorter path is found.
# Pattern: Relaxation parents let you recover the path after computing.


class Solution:
    """
    Steps:
    - Use a priority queue to process nodes by their shortest known distance.
    - One to store shortest distances, with the source node set to 0 and all
      others to infinity.
    - Another for parent nodes, setting each node as its own parent initially.

    Related: Dijkstra's algorithm.
    """

    # Function to find the shortest
    # path from node 1 to node n
    def shortestPath(self, n, m, edges):

        # Adjacency list to store graph
        adj = [[] for _ in range(n + 1)]

        # Adding the edges to the graph
        for edge in edges:
            adj[edge[0]].append((edge[1], edge[2]))
            adj[edge[1]].append((edge[0], edge[2]))

        # Using priority queue to
        # implement Dijkstra Algorithm
        pq = []

        # Distance array
        dist = [float('inf')] * (n + 1)

        # Parent array
        parent = list(range(n + 1))

        # Distance of source node
        # (node 1) to itself is zero
        dist[1] = 0

        # Push the source node to the queue.
        heapq.heappush(pq, (0, 1))

        # Until the queue is empty
        while pq:
            # Get the pair containing node having
            # minimum distance from source node
            dis, node = heapq.heappop(pq)

            # Iterate through the neighbors
            for adjNode, edWt in adj[node]:
                # If the tentative distance to
                # reach adjacent node is smaller
                # than the known distance
                if dis + edWt < dist[adjNode]:

                    # Update the known distance
                    dist[adjNode] = dis + edWt

                    # Push the new pair to priority queue
                    heapq.heappush(pq, (dis + edWt, adjNode))

                    # Update the parent of the adjNode
                    # to the recent node(where it came from)
                    parent[adjNode] = node

        # If distance to the node could not be found,
        # return an array containing -1.
        if dist[n] == float('inf'):
            return [-1]

        # Array to store the path
        path = []

        # Start from the destination node
        node = n

        # Iterate backwards from destination
        # to source through the parent array
        while parent[node] != node:
            # Add the node to the path
            path.append(node)
            # Take a step back
            node = parent[node]

        # Add the source node to the path
        path.append(1)

        # Since the path stored is in a
        # reverse order, reverse the array
        # to get the actual path
        path.reverse()

        # Add the path weight in the beginning
        path.insert(0, dist[n])

        # Return the result
        return path

# TC: O((N+M)*logN).
# SC: O(N).
