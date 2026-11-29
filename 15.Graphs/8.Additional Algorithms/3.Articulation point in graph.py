"""
Articulation point in graph

Given an undirected graph with V vertices and adjacency list adj. Find all the
vertices removing which (and edges through it) would increase the number of
connected components in the graph. The graph may be initially disconnected..
Return the vertices in ascending order. If there are no such vertices then
returns a list containing -1.

Note: Indexing is zero-based i.e nodes numbering from (0 to V-1). There might be
loops present in the graph.

Example 1:
    Input: V = 7, adj=[[1,2,3], [0], [0,3,4,5], [2,0], [2,6], [2,6], [4,5]]
    Diagram:
        0 -- 1, 2, 3
        1 -- 0
        2 -- 0, 3, 4, 5
        3 -- 2, 0
        4 -- 2, 6
        5 -- 2, 6
        6 -- 4, 5
    Output: [0, 2]
    Explanation: If we remove node 0 or node 2, the graph will be divided into 2
        or more components.

Example 2:
    Input: V = 5, adj=[[1], [0,4], [3,4], [2,4], [1,2,3]]
    Diagram:
        0 -- 1
        1 -- 0, 4
        2 -- 3, 4
        3 -- 2, 4
        4 -- 1, 2, 3
    Output: [1, 4]
    Explanation: If we remove either node 1 or node 4, the graph breaks into
        multiple components.

Constraints:
    E= Number of Edges
    1 <= V, E <= 10^4

Worked example:
    1. In triangle 0-1-2-0 with an extra edge 2-3, removing 2 isolates 3.
    2. The other vertices do not split the graph, so 2 is the articulation
       point.

Source:
https://takeuforward.org/practice/dsa/articulation-point-in-graph
"""

# =====================================================
# Solution:
# Approach: Use DFS low links to identify vertices that separate branches.
# Pattern: A non-root separates a child that cannot reach above it; roots use.


class Solution:
    """
    Steps:
    - Prepare arrays to keep track of visited nodes, discovery times, low values
      (the lowest discovery time reachable), and articulation point markers.
      Initialize a timer to record the discovery times.
    - Perform a DFS traversal for each unvisited node. Mark the current node as
      visited and set its discovery and low values to the current timer value,
      then increment the timer.
    - Traverse all adjacent nodes of the current node. If an adjacent node is
      not visited, recursively perform DFS for that node. After returning from
      the DFS call, update the low value of the current node.

    Related: Bridges in graph.
    """

    def __init__(self):
        # To store the current time during traversal
        self.timer = 1

    # Helper function to make DFS calls while
    # identifying articulation points
    def dfs(self, node, parent, vis, tin, low, mark, adj):

        # Mark the node as visited
        vis[node] = True

        # Time of insertion and the lowest time of
        # insert for node will be the current time
        tin[node] = low[node] = self.timer

        # Increment the timer
        self.timer += 1

        # To count the number of children of the node
        child = 0

        # Traverse all its neighbor
        for it in adj[node]:

            # Skip the parent
            if it == parent:
                continue

            # If a neighbor is not visited
            if not vis[it]:

                # Make a recursive DFS call
                self.dfs(it, node, vis, tin, low, mark, adj)

                #  Once the recursive DFS call returns, upate
                # the lowest time of insertion for the node
                low[node] = min(low[node], low[it])

                #  If the lowest time of insertion of the node is
                # found to be greater than the time of insertion
                # of the neighbor and it is node the starting node
                if low[it] >= tin[node] and parent != -1:

                    # Mark the node as an articulation point
                    mark[node] = True

                # Increment the child counter
                child += 1

            # Else if the neighbor is already visited
            else:

                # Update the lowest time of insertion of the node
                low[node] = min(low[node], tin[it])

        # If the node is not a starting node
        # and has more than one child
        if child > 1 and parent == -1:

            # Mark the node as an articulation point
            mark[node] = True

    # Function to determine the articulation
    # points in the given graph
    def articulationPoints(self, n, adj):

        # Visited array
        vis = [False] * n

        # To store the time of insertion(discovery time) of nodes
        tin = [-1] * n

        # To store the lowest time of insert of the nodes
        low = [-1] * n

        # To mark if a node is an articulation point
        mark = [False] * n

        # Start DFS traversal of the graph
        for i in range(n):

            # If a node is not visited
            if not vis[i]:

                # Perform DFS starting from that node
                self.dfs(i, -1, vis, tin, low, mark, adj)

        # To store the nodes that are articulation point
        ans = []

        # Traverse all nodes
        for i in range(n):

            # If the node is marked as an articulation point
            if mark[i]:
                # Add it to the result
                ans.append(i)

        # If there are no articulation points, return -1
        if len(ans) == 0:
            return [-1]

        # Return the result
        return ans

# TC: O(V+E).
# SC: O(V).
