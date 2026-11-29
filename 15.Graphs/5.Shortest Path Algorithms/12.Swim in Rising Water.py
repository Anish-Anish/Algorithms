"""
Swim in Rising Water

You are given an n × n matrix grid where grid[i][j] is the unique elevation of
cell (i, j).

Rain starts falling at time t = 0.

At any later time t >= 0, every cell is covered by water to depth t.

You may move 4-directionally (up ⇧, down ⇩, left ⇦, right ⇨) between adjacent
cells instantaneously iff the elevations of both cells are <= t.

(Think of t as “how high you’re willing to climb”: by time t every elevation <=
t is underwater and swimmable.)

Starting from the top-left cell (0, 0), return the minimum time t at which you
can reach the bottom-right cell (n - 1, n - 1).

Example 1:
    Input: grid = [[0,2],[1,3]]
    Output: 3
    Explanation:
        t = 0 → only (0,0) is reachable.
        t = 1 → cells {0,0},{1,0} reachable, but (1,1) still blocked (elevation
        3).
        t = 2 → cells {0,0},{0,1},{1,0} reachable.
        t = 3 → all cells <= 3 are flooded, so we can swim to (1,1). Minimum t =
        3.

Example 2:
    Input: grid = [[ 0, 1, 2, 3, 4],[24,23,22,21,
        5],[12,13,14,15,16],[11,17,18,19,20],[10, 9, 8, 7, 6]]
    Output: 16
    Explanation:
        The earliest moment the start and end cells belong to the same flooded
        component is t = 16.

Constraints:
    n == grid.length
    n == grid[i].length
    1 <= n <= 50
    0 <= grid[i][j] < n²
    All elevations are distinct (i.e. grid[i][j] values are unique).

Worked example:
    1. In [[0, 3], [1, 2]], go down and then right.
    2. The highest cell on that route is 2, earlier than the alternative through
       3.

Source:
https://takeuforward.org/practice/dsa/swim-in-rising-water
"""

from collections import deque
from typing import List
import heapq

# =====================================================
# Brute:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBrute:
    """
    Steps:
    - Find the maximum elevation value present in the grid. This is the highest
      possible water level that might be needed.
    - For each possible time value starting from zero up to this maximum
      elevation.
    - Check if the starting cell’s elevation is less than or equal to the
      current time. If not, it is not reachable at this time.

    Related: Network Delay Time.
    """

    # This method takes a 2D list 'grid' of elevations
    # and returns the smallest time 't' for which a path exists.
    def swimInWater(self, grid: List[List[int]]) -> int:
        # Get size n of n x n grid
        n = len(grid)

        # 'maxElev' will store the maximum elevation in the grid
        maxElev = 0

        # Loop over all cells to find the maximum elevation
        for i in range(n):
            for j in range(n):
                maxElev = max(maxElev, grid[i][j])

        # Try each time 't' from 0 to maxElev
        for t in range(maxElev + 1):
            # If we can reach (n-1, n-1) at time t, return t
            if self.canReach(grid, n, t):
                return t

        # If nothing smaller works, return maxElev
        return maxElev

    # Helper method to check if we can reach destination at time t
    def canReach(self, grid: List[List[int]], n: int, t: int) -> bool:
        # If the starting cell has elevation more than t, cannot start
        if grid[0][0] > t:
            return False

        # 'visited' keeps track of visited cells for BFS
        visited = [[False] * n for _ in range(n)]

        # Queue for BFS; each element is a tuple (row, col)
        q = deque()

        # Start BFS from (0,0)
        q.append((0, 0))
        visited[0][0] = True

        # Directions: down, up, right, left
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        # Standard BFS loop
        while q:
            r, c = q.popleft()

            # If we reached bottom-right, path exists
            if r == n - 1 and c == n - 1:
                return True

            # Try all four neighbors
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                # Check boundaries and conditions
                if 0 <= nr < n and 0 <= nc < n \
                   and not visited[nr][nc] \
                   and grid[nr][nc] <= t:
                    visited[nr][nc] = True
                    q.append((nr, nc))

        # Could not reach destination
        return False

# TC: O(n⁴).
# SC: O(n²).

# =====================================================
# Optimal:
# Approach: Minimize the highest elevation along a path.
# Pattern: A route becomes usable only when water reaches its tallest cell.


class Solution:
    """
    Steps:
    - Use a priority-based structure that always gives access to the cell with
      the smallest current path cost, where the path cost is defined as the
      maximum elevation seen from the start to that cell.
    - Initialize this structure with the starting cell, using its elevation as
      the initial cost.
    - Maintain a visited structure to ensure that each cell is processed at most
      once.

    Related: Network Delay Time.
    """

    # This method uses a Dijkstra-like algorithm on the grid.
    def swimInWater(self, grid: List[List[int]]) -> int:
        # Get dimension n of n x n grid
        n = len(grid)

        # 2D list to mark visited cells (initially all False)
        visited = [[False] * n for _ in range(n)]

        # Min-heap to store states: (current cost, row, col)
        # Start with the top-left cell
        min_heap = []

        # Push the starting cell with its elevation as the initial cost
        heapq.heappush(min_heap, (grid[0][0], 0, 0))

        # Mark starting cell as visited
        visited[0][0] = True

        # 4 directions: down, up, right, left
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        # Process cells while heap is not empty
        while min_heap:
            # Pop the cell with the smallest current path cost
            cost, r, c = heapq.heappop(min_heap)

            # If we reached bottom-right, cost is the answer
            if r == n - 1 and c == n - 1:
                return cost

            # Explore neighbors
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                # Check boundaries and visited status
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    # Mark neighbor as visited
                    visited[nr][nc] = True

                    # Cost to reach neighbor is max of current cost and neighbor
                    # elevation
                    new_cost = max(cost, grid[nr][nc])

                    # Push the neighbor into the min-heap
                    heapq.heappush(min_heap, (new_cost, nr, nc))

        # For valid inputs, we should never reach this line
        return -1

# TC: O(n² log n).
# SC: O(n²).
