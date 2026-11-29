"""
Find the city with the smallest number of neighbors

There are n cities numbered from 0 to n-1. Given the array edges where edges[i]
= [from_i, to_i,weight_i] represents a bidirectional and weighted edge between
cities from_i and to_i, and given the integer distance Threshold. Find out a
city with the smallest number of cities that are reachable through some path and
whose distance is at most Threshold Distance.

If there are multiple such cities, our answer will be the city with the greatest
number.

Example 1:
    Input: N=4, M=4, edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]],
        distanceThreshold = 4
    Diagram:
                          (1)
                       ─── │ ───
                   3───    │    ────
                ────       │        ───
             ───           │           ───
          (0)              │             ─(3)
                           │       ──────
                           │  ─────
                          (2)─
    Output: 3
    Explanation:
        The adjacent cities for each city at a distanceThreshold are =
        City 0 →[City 1, City 2]
        City 1 →[City 0, City 2, City 3]
        City 2 →[City 0, City 1, City 3]
        City 3 →[City 1, City 2]
        Here, City 0 and City 3 have a minimum number of cities
        i.e. 2 within distanceThreshold. So, the result will be the
        city with the largest number. So, the answer is City 3.

Example 2:
    Input: N=3, M=2, edges = [[0,1,1],[0,2,3]], distanceThreshold = 2
    Diagram:
                      (0)
                     ╱   ╲
                 1╱╱╱     ╲╲╲3
                 ╱           ╲
              ╱╱╱             ╲╲╲
             ╱                   ╲
          (1)                     (2)
    Output: 2
    Explanation:
        City 0 -> City 1,
        City 1 → City 0,
        City 2 → no City
        Hence, 2 is the answer.

Constraints:
    1 <= n <= 100
    1 <= m <= n*(n-1)/2
    length(edges[i]) == 3
    0 <= from_i < to_i < n
    1 <= weight_i , distanceThreshold <= 10^4
    All pairs (from_i, to_i) are distinct

Worked example:
    1. On 0-1-2 with both edges of weight 1 and threshold 1, each endpoint
       reaches one neighbor.
    2. The middle reaches two, so the endpoint with greater index, 2, wins.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Graphs / Shortest Path Algorithms
"""

# =====================================================
# Solution:
# Approach: Compute reachable counts from shortest distances under the.
# Pattern: Count every destination at most the threshold and apply the tie.


class Solution:
    """
    Steps:
    - Represent the cities and the bidirectional weighted edges using an
      adjacency matrix. Initialize all distances to a large value (infinity)
      except for the direct edges between cities.
    - Apply the Floyd-Warshall algorithm to compute the shortest paths between
      all pairs of cities. This algorithm iteratively updates the distance
      between any two cities through an intermediate city if it offers a shorter
      path.
    - For each city, count the number of cities that are reachable within the
      given distance threshold.

    Related: Floyd warshall algorithm.
    """

    # Function to find the city with
    # the smallest number of neighbors.
    def findCity(self, n, m, edges, distanceThreshold):

        # Adjacency matrix to store the graph
        adjMat = [[1e9] * n for _ in range(n)]

        # Filling up the adjacency matrix
        for it in edges:
            adjMat[it[0]][it[1]] = it[2]
            adjMat[it[1]][it[0]] = it[2]

        # Applying Floyd Warshall Algorithm

        # For intermediate node k
        for k in range(n):

            # node i ---> node j
            for i in range(n):
                for j in range(n):
                    adjMat[i][j] = (
                        min(adjMat[i][j], adjMat[i][k] + adjMat[k][j])
                    )

        # To store the minimum count of neighbors
        minCount = int(1e9)

        # To store the answer (city having
        # smallest number of neighbors)
        ans = -1

        # Check every city
        for i in range(n):

            # To count the neighbors of given city
            # having distance lesser than threshold
            count = 0

            # City i ---> City j
            for j in range(n):

                # If the distance to reach city j from
                # city i is less than threshold
                if i != j and adjMat[i][j] <= distanceThreshold:

                    # Increment count
                    count += 1

            # if current count is less than minimum count
            if count < minCount:

                # Update minimum count
                minCount = count

                # Store the answer
                ans = i

            # Else if current count is
            # equal to minimum count
            elif count == minCount:

                # Update the answer (to store
                # city with greater number)
                ans = i

        # Return the resulting city as answer
        return ans

# TC: O(N3).
# SC: O(N^2).
