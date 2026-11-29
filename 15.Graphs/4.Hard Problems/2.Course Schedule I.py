"""
Course Schedule I

There are a total of N tasks, labeled from 0 to N-1. Given an array arr where
arr[i] = [a, b] indicates that you must take course b first if you want to take
course a. Find if it is possible to finish all tasks.

Example 1:
    Input: N = 4, arr = [[1,0],[2,1],[3,2]]
    Output: True
    Explanation: It is possible to finish all the tasks in the order : 0 1 2 3.
        First, we will finish task 0. Then we will finish task 1, task 2, and
        task 3.

Example 2:
    Input: N = 4, arr = [[0,1],[3,2],[1,3],[3,0]]
    Output: False
    Explanation: It is impossible to finish all the tasks. Let’s analyze the
        pairs:
        For pair {0, 1} -> we need to finish task 1 first and then task 0.
        (order : 1 0).
        For pair{3, 2} -> we need to finish task 2 first and then task 3.
        (order: 2 3).
        For pair {1, 3} -> we need to finish task 3 first and then task 1.
        (order: 3 1).
        But for pair {3, 0} -> we need to finish task 0 first and then task 3
        but task 0 requires task 1 and task 1 requires task 3. So, it is not
        possible to finish all the tasks.

Constraints:
    1 <= N <= 2000
    0 <= arr.length <= 5000
    arr[i].length == 2
    0 <= arr[i][0], arr[i][1] < N
    All the pairs arr[i] are unique.

Worked example:
    1. For prerequisites [1, 0] and [2, 1], take 0 first, then 1, then 2.
    2. All courses can be completed, so return true.

Source:
https://takeuforward.org/practice/dsa/course-schedule-i
"""

from collections import deque

N = 4

# =====================================================
# Solution:
# Approach: Check whether prerequisite edges admit a complete schedule.
# Pattern: A directed cycle makes all courses in that cycle impossible to.


class Solution:
    """
    Steps:
    - Using the dependencies of courses, prepare a directed graph.
    - Get the topological ordering of the graph formed.
    - If the topological ordering contains all nodes, all the courses can be
      completed in that order.

    Related: Find eventual safe states.
    """

    # Function to return the topological
    # sorting of given graph
    def topoSort(self, V, adj):

        # To store the In-degrees of nodes
        inDegree = [0] * V

        # Update the in-degrees of nodes
        for i in range(V):

            for it in adj[i]:
                # Update the in-degree
                inDegree[it] += 1

        # To store the result
        ans = []

        # Queue to facilitate BFS
        q = deque()

        # Add the nodes with no in-degree to queue
        for i in range(V):
            if inDegree[i] == 0:
                q.append(i)

        # Until the queue is empty
        while q:

            # Get the node
            node = q.popleft()

            # Add it to the answer
            ans.append(node)

            # Traverse the neighbours
            for it in adj[node]:

                # Decrement the in-degree
                inDegree[it] -= 1

                # Add the node to queue if
                # its in-degree becomes zero
                if inDegree[it] == 0:
                    q.append(it)

        # Return the result
        return ans

    # Function to determine if all
    # the tasks can be finished
    def canFinish(self, N, arr):

        # To store the graph
        adj = [[] for _ in range(N)]

        # Form the graph
        for it in arr:
            u = it[0]
            v = it[1]

            # Add the edge v-> u
            adj[v].append(u)

        # Get the topological ordering of graph
        topo = self.topoSort(N, adj)

        # If it doesn't contain
        # all nodes, return false
        if len(topo) < N:
            return False

        # Return true otherwise
        return True

# TC: O(V+E).
# SC: O(V+E).
