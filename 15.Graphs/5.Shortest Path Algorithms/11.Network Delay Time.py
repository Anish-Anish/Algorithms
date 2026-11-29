"""
Network Delay Time

You are given a directed weighted graph representing a communication network
with n nodes, numbered from 1 … n.

The graph is provided as an edge list times, where each record is of the form
(ui, vi, wi) where,

ui — the source node of the directed edge

vi — the target node of the directed edge

wi — the time it takes for a signal to travel from ui to vi (non-negative and
integer)

A single signal is injected at node k at time 0.

The signal propagates 1-way along the directed edges; whenever it reaches a
node, that node immediately retransmits the signal to all of its outgoing
neighbors, each traversal taking exactly the edge’s weight wi units of time.

Return the minimum time required for every node in the network to receive the
signal.

If some node is unreachable, return -1.

Example 1:
    Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
    Output: 2
    Explanation:
        2 →1 (1 unit) 2 →3 (1 unit) →4 ( +1 unit )
        The last node (4) gets the signal at time 2.

Example 2:
    Input: times = [[1,2,1]], n = 2, k = 1
    Output: 1
    Explanation:
        Direct edge 1 → 2 delivers the signal in 1 unit of time.

Constraints:
    1 <= k <= n <= 100
    1 <= times.length <= 6000
    times[i].length == 3
    1 <= ui, vi <= n, with ui != vi
    0 <= wi <= 100
    Every ordered pair (ui, vi) appears at most once in times (no parallel
        edges).

Worked example:
    1. With 1 -> 2 of weight 2 and 2 -> 3 of weight 3, start at 1.
    2. Node 2 hears at time 2 and node 3 at time 5, so the delay is 5.

Source:
https://takeuforward.org/practice/dsa/network-delay-time
"""

import heapq

# =====================================================
# Solution:
# Approach: Find shortest signal-arrival times from the starting node.
# Pattern: The final arrival is the maximum of all finite earliest arrivals.


class Solution:
    """
    Steps:
    - Model the network as a directed weighted graph using the given edge list.
    - Use a shortest-path algorithm suitable for non-negative weights to
      determine the minimum time the signal takes to reach each node from the
      starting node.
    - Traverse the graph, updating the shortest travel time to each node
      whenever a faster path is found.

    Related: Find the city with the smallest number of neighbors.
    """

    def networkDelayTime(self, times, n, k):
        # Build adjacency list
        graph = [[] for _ in range(n + 1)]
        for u, v, w in times:
            graph[u].append((v, w))

        # Initialize distance array with infinity
        dist = [float('inf')] * (n + 1)
        dist[k] = 0 # start at node k

        # Min-heap priority queue (distance, node)
        pq = [(0, k)]

        while pq:
            d, u = heapq.heappop(pq)
            # Skip if already found shorter path
            if d > dist[u]:
                continue

            # Traverse neighbors
            for v, w in graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))

        # Maximum distance among all nodes
        max_time = max(dist[1:])
        return -1 if max_time == float('inf') else max_time

# TC: O(E log N).
# SC: O(N + E).
