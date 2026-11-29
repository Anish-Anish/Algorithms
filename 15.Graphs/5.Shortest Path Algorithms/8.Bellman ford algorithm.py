"""
Bellman ford algorithm

Given a weighted and directed graph of V vertices and E edges. An edge is
represented as [ai, bi, wi], meaning there is a directed edge from a_i to b_i
having weight w_i. Find the shortest distance of all the vertices from the
source vertex S. If a vertex can't be reached from the S then mark the distance
as 10^9.

If the graph contains a negative cycle then return -1 in a list.

Example 1:
    Input: V = 6, Edges = [[3, 2, 6], [5, 3, 1], [0, 1, 5], [1, 5, -3], [1, 2,
        -2], [3, 4, -2], [2, 4, 3]], S = 0
    Diagram:
          (0)
           │
           │
           │
           │
           ▼           -2
          (1)────────────────────▶(2)───       3
           │                       ▲    ───────
           │3                      │           ─────────
           │                       │                    ─▶(4)
           │                       │           ─────────
           ▼           1           │    ───────
          (5)────────────────────▶(3)───
    Output: 0 5 3 3 1 2
    Explanation:
        For node 1, shortest path is 0->1 (distance=5).
        For node 2, shortest path is 0->1->2 (distance=3)
        For node 3, shortest path is 0->1->5->3 (distance=3)
        For node 4, shortest path is 0->1->5->3->4 (distance=1)
        For node 5, shortest path is 0->1->5 (distance=2)

Example 2:
    Input: V = 2, Edges = [[0,1,9]], S = 0
    Output: 0 9
    Explanation: For node 1, the shortest path is 0->1 (distance=9)

Constraints:
    1 <= V <= 500
    1 <= E <= V*(V-1)
    -1000 <= edges[i][3] <= 1000
    0 <= S < V

Worked example:
    1. From 0, costs to 1 and 2 are 4 and 5, and edge 1 -> 2 has cost -2.
    2. Relaxing through 1 improves the cost to 2 to 2.

Source:
https://takeuforward.org/practice/dsa/bellman-ford-algorithm
"""

# =====================================================
# Solution:
# Approach: Relax edges repeatedly and check for another improvement.
# Pattern: Negative edges are safe unless a reachable negative cycle keeps.


class Solution:
    """
    Steps:
    - Initialize a distance array with a very large value (1e9) for all
      vertices. Set the distance of the source vertex to 0.
    - Perform edge relaxation on all edges for V-1 times, where V is the number
      of vertices i.e., check if the known distance to the destination vertex
      can be minimized by taking the edge. If yes, update the distance.
    - Perform an additional iteration over all edges to check for negative
      weight cycles. If any distance can still be minimized, a negative cycle
      exists in the graph, and the algorithm returns {-1}.

    Related: Number of ways to arrive at destination.
    """

    # Function to implement
    # Bellman Ford Algorithm
    def bellman_ford(self, V, edges, S):

        # To store the distance
        dist = [int(1e9)] * V

        # Distance of source from itself is zero
        dist[S] = 0

        # Repeat for V-1 times
        for _ in range(V-1):

            # Iterate on all the edges
            for u, v, wt in edges:

                # Edge relaxation
                if (dist[u] != int(1e9) and
                    dist[u] + wt < dist[v]):

                    # Updating the known distance
                    dist[v] = dist[u] + wt

        # An extra relaxation to check if the
        # graph consists of a negative cycle
        for u, v, wt in edges:

            # If edge relaxation is possible,
            # negative cycle exists
            if (dist[u] != int(1e9) and
                dist[u] + wt < dist[v]):

                # Return [-1]
                return [-1]

        # Return the computed result
        return dist

# TC: O(V*E).
# SC: O(V).
