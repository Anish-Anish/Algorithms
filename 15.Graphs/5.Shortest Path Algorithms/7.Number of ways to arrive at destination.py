"""
Number of ways to arrive at destination

A city consists of n intersections numbered from 0 to n - 1 with bi-directional
roads between some intersections. The inputs are generated such that one can
reach any intersection from any other intersection and that there is at most one
road between any two intersections.

Given an integer n and a 2D integer array ‘roads’ where roads[i] = [u_i, v_i,
time_i] means that there is a road between intersections u_i and v_i that takes
time_i minutes to travel. Determine the number of ways to travel from
intersection 0 to intersection n - 1 in the shortest amount of time.

Since the answer may be large, return it modulo 10^9 + 7.

Example 1:
    Input: n=7, m=10, roads= [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6
        ,5,1],[2,5,1],[0,4,5],[4,6,2]]
    Diagram:
                            ─(0)─────────────
                    2  ─────     ────        ────────────(4)
                   ────              ─────                 ╲
              ─────                       ───── 7           ╲╲
          (1)───        3                      ────           ╲
            ╲╲  ────────                           ─────       ╲
              ╲ 3       ─────────                   3   ─────   ╲╲
               ╲╲                ───(3)─────────────         ──── ╲
                 ╲╲                   ╲╲            ──────────────(6)
                   ╲                    ╲╲1                   ────
                    ╲╲                    ╲╲              ────
                     (2)─────      1        ╲╲        ────
                             ─────────────    ╲╲  ────
                                          ─────(5)
    Output: 4
    Explanation:
        The four ways to get there in 7 minutes (which is the shortest
        calculated time) are:
        - 0 6
        - 0 4 6
        - 0 1 2 5 6
        - 0 1 3 5 6

Example 2:
    Input: n=6, m=8, roads=
        [[0,5,8],[0,2,2],[0,1,1],[1,3,3],[1,2,3],[2,5,6],[3,4,2],[4,5,2]]
    Diagram:
                                 ─(0)─
                            ───── ╱   ─────
                       ─────      ╱        ─────
                   ────         2╱              ────
              ─────              ╱                  ─────
          (1)──                 ╱                      ───(5)
           │   ──────          ╱            6──────────    │
           │         ──────    ╱   ──────────              │
           │               ──(2)───                        │
           │                                               │
           │                                               │
           │                       2                       │
          (3)─────────────────────────────────────────────(4)
    Output: 3
    Explanation:
        The three ways to get there in 8 minutes (which is the shortest
        calculated time) are:
        - 0 5
        - 0 2 5
        - 0 1 3 4 5

Constraints:
    1 <= n <= 200
    n - 1 <= roads.length <= n * (n - 1) / 2
    roads[i].length == 3
    0 <= u_i, v_i <= n - 1
    1 <= time_i <= 10^9
    u_i != v_i

Worked example:
    1. Routes 0-1-3 and 0-2-3 cost 1+2 and 2+1, respectively.
    2. They are tied at cost 3, so there are two shortest ways.

Source:
https://takeuforward.org/practice/dsa/number-of-ways-to-arrive-at-destination
"""

import heapq
from collections import defaultdict
from typing import List

# =====================================================
# Solution:
# Approach: Maintain both distance and count during shortest-path relaxation.
# Pattern: Equal-distance arrivals add ways, and a shorter one replaces them.


class Solution:
    """
    Steps:
    - The city is modeled as a graph with intersections as nodes and roads as
      edges. Each edge has a weight representing the travel time. The graph is
      stored in an adjacency list for easy traversal.
    - If an equally short path is found, the number of ways from the current
      intersection is added to the neighbor's count, ensuring large numbers are
      handled using modulo 109 + 7.
    - After processing all intersections, return the number of ways to reach the
      destination in the shortest time, modulo 109 + 7.

    Related: Minimum multiplications to reach end.
    """

    # Function to get the number of ways to arrive
    # at destinations in shortest possible time
    def countPaths(self, n: int, roads: List[List[int]]) -> int:

        mod = 10**9 + 7 # Mod value

        # To store the graph
        adj = defaultdict(list)

        # Adding the edges to the graph
        for it in roads:
            adj[it[0]].append((it[1], it[2]))
            adj[it[1]].append((it[0], it[2]))

        # Array to store the minimum
        # time to get to nodes
        minTime = [float('inf')] * n

        # To store the number of
        # ways to reach nodes
        ways = [0] * n

        # Priority queue to store: {time, node}
        pq = []

        # Initial configuration
        minTime[0] = 0
        ways[0] = 1
        heapq.heappush(pq, (0, 0))

        # Until the priority queue is empty
        while pq:

            # Get the element
            time, node = heapq.heappop(pq)

            # Traverse its neighbors
            for adjNode, travelTime in adj[node]:

                # If the current time taken is less than
                # earlier known time to reach adjacent node
                if minTime[adjNode] > time + travelTime:

                    # Update the time to reach adjacent node
                    minTime[adjNode] = time + travelTime

                    # Update the number of ways
                    ways[adjNode] = ways[node]

                    # Add the new element in priority queue
                    heapq.heappush(pq, (minTime[adjNode], adjNode))

                # Else if the current time taken is same as
                # earlier known time to reach adjacent node
                elif minTime[adjNode] == time + travelTime:

                    # Update the number of ways
                    # to reach adjacent nodes
                    ways[adjNode] = (ways[adjNode] + ways[node]) % mod

        # Return the result
        return ways[n - 1] % mod

# TC: O(M*logN).
# SC: O(N).
