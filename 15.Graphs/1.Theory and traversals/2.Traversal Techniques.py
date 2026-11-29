"""
Traversal Techniques

Given an undirected connected graph with V vertices numbered from 0 to V-1, the
task is to implement both Depth First Search (DFS) and Breadth First Search
(BFS) traversals starting from the 0th vertex.

The graph is represented using an array/vector of edges, where each element is a
pair [u, v] indicating an undirected edge between vertex u and vertex v.

Example 1:
    Input: V = 5, edges = [ [0, 1], [0, 2], [0, 3], [2, 4] ]
    Diagram:
        0 --- 1
        0 --- 2
        0 --- 3
        2 --- 4
    Output: [0, 2, 4, 3, 1], [0, 2, 3, 1, 4]
    Explanation:
        DFS: Start from vertex 0. Visit vertex 2, then vertex 4, backtrack to
        vertex 0, then visit vertex 3, and finally vertex 1. The traversal is 0
        → 2 → 4 → 3 → 1.
        BFS: Start from vertex 0. Visit vertices 2, 3, and 1 (in the order they
        appear in the adjacency list). Then, visit vertex 4 from vertex 2. The
        traversal is 0 → 2 → 3 → 1 → 4.

Example 2:
    Input: V = 4, edges = [ [0, 1], [0, 3], [1, 2] ]
    Output: [0, 1, 2, 3], [0, 1, 3, 2]
    Explanation:
        DFS: Start from vertex 0. Visit vertex 1, then vertex 2, backtrack to
        vertex 0, then visit vertex 3. The traversal is 0 → 1 → 2 → 3.
        BFS: Start from vertex 0. Visit vertices 1 and 3, then visit vertex 2
        from vertex 1. The traversal is 0 → 1 → 3 → 2.

Constraints:
    E= Number of Edges
    1 <= V, E <= 10^4

Worked example:
    1. In an undirected star with 0 connected to 1 and 2, start at 0.
    2. Visiting neighbors in increasing order yields 0, 1, 2 for both
       traversals.

Source:
https://takeuforward.org/practice/dsa/traversal-techniques
"""

from collections import deque

# =====================================================
# BFS:
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class SolutionBFS:
    """
    Steps:
    - Mark all nodes as unvisited. Create an empty queue.
    - Enqueue the source node. Mark the source node as visited.
    - While the queue is not empty.

    Related: Connected Components.
    """

    # Helper function to perform BFS traversal from the node
    def bfs(self, node, adj, vis, ans):
        # Queue data structure
        q = deque()

        # Push the starting node
        q.append(node)

        # Until the queue is empty
        while q:
            # Get the node
            node = q.popleft()

            # Add the node to answer
            ans.append(node)

            # Traverse for all its neighbours
            for it in adj[node]:
                # If the neighbour has previously not been visited
                if not vis[it]:
                    vis[it] = True
                    q.append(it)

    # Helper function to recursively perform DFS from the node
    def dfs(self, node, adj, vis, ans):
        # Mark the node as visited
        vis[node] = True

        # Add the node to the result
        ans.append(node)

        # Traverse all its neighbours
        for it in adj[node]:
            # If the neighbour is not visited
            if not vis[it]:
                # Perform DFS recursively
                self.dfs(it, adj, vis, ans)

    # Function to return a list containing the DFS traversal of the graph
    def dfsOfGraph(self, V, edges):
        vis = [False] * V
        ans = []

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])  # Assuming undirected graph

        # Traverse all the nodes
        for i in range(V):
            if not vis[i]:
                # Call DFS from that node
                self.dfs(i, adj, vis, ans)

        return ans

    # Function to return a list containing the BFS traversal of the graph
    def bfsOfGraph(self, V, edges):
        vis = [False] * V
        ans = []

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])  # Assuming undirected graph

        # Traverse all the nodes
        for i in range(V):
            if not vis[i]:
                # Mark the node as visited
                vis[i] = True

                # Call BFS from that node
                self.bfs(i, adj, vis, ans)

        return ans

# TC: O(V+E).
# SC: O(V).

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class Solution:
    """
    Steps:
    - Mark all nodes as unvisited. Create an empty stack or use recursion.
    - Push the source node onto the stack (or call the recursive function with
      the source node). Mark the source node as visited.
    - While the stack is not empty.

    Related: Connected Components.
    """

    # Helper function to perform BFS traversal from the node
    def bfs(self, node, adj, vis, ans):
        # Queue data structure
        q = deque()

        # Push the starting node
        q.append(node)

        # Until the queue is empty
        while q:
            # Get the node
            node = q.popleft()

            # Add the node to answer
            ans.append(node)

            # Traverse for all its neighbours
            for it in adj[node]:
                # If the neighbour has previously not been visited
                if not vis[it]:
                    vis[it] = True
                    q.append(it)

    # Helper function to recursively perform DFS from the node
    def dfs(self, node, adj, vis, ans):
        # Mark the node as visited
        vis[node] = True

        # Add the node to the result
        ans.append(node)

        # Traverse all its neighbours
        for it in adj[node]:
            # If the neighbour is not visited
            if not vis[it]:
                # Perform DFS recursively
                self.dfs(it, adj, vis, ans)

    # Function to return a list containing the DFS traversal of the graph
    def dfsOfGraph(self, V, edges):
        vis = [False] * V
        ans = []

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])  # Assuming undirected graph

        # Traverse all the nodes
        for i in range(V):
            if not vis[i]:
                # Call DFS from that node
                self.dfs(i, adj, vis, ans)

        return ans

    # Function to return a list containing the BFS traversal of the graph
    def bfsOfGraph(self, V, edges):
        vis = [False] * V
        ans = []

        # Create adjacency list from edges
        adj = [[] for _ in range(V)]
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])  # Assuming undirected graph

        # Traverse all the nodes
        for i in range(V):
            if not vis[i]:
                # Mark the node as visited
                vis[i] = True

                # Call BFS from that node
                self.bfs(i, adj, vis, ans)

        return ans

# TC: O(V+E).
# SC: O(V).
