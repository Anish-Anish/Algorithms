"""
Cheapest flight within K stops

There are n cities and m edges connected by some number of flights. Given an
array of flights where flights[i] = [ from_i, to_i, price_i] indicates that
there is a flight from city from_i to city to_i with cost price_i. Given three
integers src, dst, and k, and return the cheapest price from src to dst with at
most k stops. If there is no such route, return -1.

Example 1:
    Input: n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]],
        src = 0, dst = 3, k = 1
    Diagram:
                         ─(0)◀
                   100───     ───  100
                 ─────           ─────
              ───          100        ───
          (1)┼───────────────────────────┼(2)
              ───  600             200───
                 ─────           ─────
                      ───     ───
                         ▶(3)◀
    Output: 700
    Explanation: The optimal path with at most 1 stops from city 0 to 3 is
        marked in red and has cost 100 + 600 = 700.
        Note that the path through cities [0,1,2,3] is cheaper but is invalid
        because it uses 2 stops.

Example 2:
    Input: n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k
        = 1
    Diagram:
                      (0)
                     ╱   ╲
                 1╱╱╱     ╲╲╲500
                 ╱           ╲
              ╱╱╱             ╲╲╲
             ↙         100       ↘
          (1)────────────────────▶(2)
    Output: 200
    Explanation: The optimal path with at most 1 stops from city 0 to 2 is
        marked in red and has cost 100 + 100 = 200.

Constraints:
    1 <= n <= 100
    0 <= flights.length <= (n * (n - 1) / 2)
    flights[i].length == 3
    0 <= from_i, to_i < n
    from_i != to_i
    1 <= price_i <= 10^4
    There will not be any multiple flights between the two cities.
    0 <= src, dst, k < n

Worked example:
    1. Direct flight 0 -> 2 costs 7. Flights 0 -> 1 and 1 -> 2 cost 2 each.
    2. With one stop allowed, take the two-flight route for cost 4.

Source:
https://takeuforward.org/practice/dsa/cheapest-flight-within-k-stops
"""

from collections import deque
from typing import List

# =====================================================
# Solution:
# Approach: Track cost together with the number of edges used.
# Pattern: A cheap route may still be unusable if it needs too many stops.


class Solution:
    """
    Steps:
    - The cities and flights are represented as a graph using an adjacency list.
      Each city is a node, and each flight is an edge with an associated cost.
    - The traversal begins from the source city, with an initial cost of 0 and 0
      stops. For each city dequeued, all its neighboring cities are explored.
    - If a cheaper cost to reach a neighboring city is found and the number of
      stops does not exceed k, the neighboring city is enqueued with the updated
      cost and incremented stop count.

    Related: Path with minimum effort.
    """

    # Function to find cheapest price from
    # src to dst with at most k stops
    def CheapestFlight(self, n: int, flights: List[List[int]],
                       src: int, dst: int, k: int) -> int:

        # To store the graph
        adj = [[] for _ in range(n)]

        # Adding edges to the graph
        for it in flights:
            adj[it[0]].append((it[1], it[2]))

        # To store minimum distance
        minDist = [float('inf')] * n
        minDist[src] = 0
        # Queue storing the elements of
        # the form {stops, {node, dist}}
        q = deque([(0, src, 0)])

        # Until the queue is empty
        while q:

            # Get the element from queue
            stops, node, dist = q.popleft()

            # If the number of stops taken exceed k,
            # skip and move to the next element
            if stops > k:
                continue

            # Traverse all the neighbors
            for adjNode, edgeWt in adj[node]:

                # If the tentative distance to reach adjacent
                # node is smaller than the known distance
                # and number of stops doesn't exceed k
                if (dist + edgeWt < minDist[adjNode] and
                    stops <= k):

                    # Update the known distance
                    minDist[adjNode] = dist + edgeWt

                    # Add the new element to queue
                    q.append((stops + 1, adjNode, dist + edgeWt))

        # If the destination is unreachable, return -1
        if minDist[dst] == float('inf'):
            return -1

        # Otherwise return the result
        return minDist[dst]

# TC: O((N+M*K)).
# SC: O(M+N*K).
