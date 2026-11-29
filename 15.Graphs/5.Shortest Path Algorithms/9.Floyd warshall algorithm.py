"""
Floyd warshall algorithm

Given a graph of V vertices numbered from 0 to V-1. Find the shortest distances
between every pair of vertices in a given edge-weighted directed graph. The
graph is represented as an adjacency matrix of size n x n. Matrix[i][j] denotes
the weight of the edge from i to j. If matrix[i][j]=-1, it means there is no
edge from i to j.

Example 1:
    Input: matrix = [[0, 2, -1, -1],[1, 0, 3, -1],[-1, -1, 0, 1],[3, 5, 4, 0]]
    Output: [[0, 2, 5, 6], [1, 0, 3, 4], [4, 6, 0, 1], [3, 5, 4, 0]]
    Explanation: matrix[0][0] is storing the distance from vertex 0 to vertex 0,
        the distance from vertex 0 to vertex 1 is 2 and so on.

Example 2:
    Input: matrix = [[0,25],[-1,0]]
    Output: [[0, 25],[-1, 0]]
    Explanation: The matrix already contains the shortest distance.

Constraints:
    1 <= n <= 100
    -1 <= matrix[ i ][ j ] <= 1000

Worked example:
    1. If 0 -> 1 costs 2 and 1 -> 2 costs 3, a direct 0 -> 2 cost of 7 can
       improve.
    2. Using intermediate 1 gives 0 -> 2 cost 5.

Source:
https://takeuforward.org/practice/dsa/floyd-warshall-algorithm
"""

# =====================================================
# Solution:
# Approach: Use every vertex in turn as an allowed intermediate.
# Pattern: An all-pairs route either uses the new intermediate or keeps its old


class Solution:
    """
    Steps:
    - Initialize a distance matrix to store the minimum distance between each
      pair of nodes with the adjacency matrix of the graph.
    - Start updating the distance matrix considering each node as an
      intermediate node for all possible pairs of nodes.
    - Consider (i, j) as a pair of nodes representing source and destination
      nodes respectively and an intermediate node k, there can be three possible
      scenarios.

    Related: Bellman ford algorithm.
    """

    # Function to find the shortest distance
    # between every pair of vertices.
    def shortestDistance(self, matrix):

        # Getting the number of nodes
        n = len(matrix)

        # For each intermediate node k
        for k in range(n):

            # Check for every (i, j) pair of nodes
            for i in range(n):
                for j in range(n):

                    # If k is not an intermediate
                    # node, skip the iteration
                    if matrix[i][k] == -1 or matrix[k][j] == -1:
                        continue

                    # If no direct edge from
                    # i to v is present
                    if matrix[i][j] == -1:

                        # Update the distance
                        matrix[i][j] = matrix[i][k] + matrix[k][j]

                    # Else update the distance to
                    # minimum of both paths
                    else:
                        matrix[i][j] = (
                            min(matrix[i][j], matrix[i][k] + matrix[k][j])
                        )

# TC: O(N3).
# SC: O(N^2).
