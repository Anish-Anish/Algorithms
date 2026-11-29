"""
Alien Dictionary

Given a sorted dictionary of an alien language having N words and K starting
alphabets of a standard dictionary. Find the order of characters in the alien
language.

There may be multiple valid orders for a particular test case, thus you may
return any valid order as a string. The output will be True if the order
returned by the function is correct, else False denoting an incorrect order. If
the given arrangement of words is inconsistent with any possible letter
ordering, return an empty string "".

Example 1:
    Input: N = 5, K = 4, dict = ["baa","abcd","abca","cab","cad"]
    Output: b d a c
    Explanation:
        Compare every pair of consecutive words and consider only their first
        differing characters:
        "baa" and "abcd" first differ at index 0: b vs. a. Since "baa" appears
        first, b must come before a.
        "abcd" and "abca" first differ at index 3: d vs. a. Therefore, d must
        come before a.
        "abca" and "cab" first differ at index 0: a vs. c. Therefore, a must
        come before c.
        "cab" and "cad" first differ at index 2: b vs. d. Therefore, b must come
        before d.
        These constraints produce the valid ordering [b, d, a, c].

Example 2:
    Input: N = 3, K = 3, dict = ["caa","aaa","aab"]
    Output: c a b
    Explanation: Similarly, if we analyze the consecutive pair
        for this example, we will figure out [‘c’, ‘a’, ‘b’] is
        a valid ordering.

Constraints:
    1 <= N <= 300
    1 <= K <= 26
    1 <= dict[i].length <= 50

Worked example:
    1. From "ba", "bc", "ac", and "cab", infer a before c and b before a.
    2. The resulting letter order is "bac".

Source:
https://takeuforward.org/practice/dsa/alient-dictionary
"""

from collections import deque

N = 5

K = 4

# =====================================================
# Solution:
# Approach: Infer letter-order constraints from the first mismatch of adjacent.
# Pattern: Later characters do not affect the order after the first mismatch.


class Solution:
    """
    Steps:
    - Initialise a graph with nodes equal to the number of required letters. The
      letters from 'a' to 'z' can be represented as numbers from 0 to 26 for
      easier understanding.
    - Compare the consecutive pair of words, and find the differentiating
      letter. Compare the letters to add an edge to the graph.
    - Once the graph is prepared, get the topological ordering of the graph
      formed.

    Related: Course Schedule II.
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

                # Add the node to queue if its in-degree becomes zero
                if inDegree[it] == 0:
                    q.append(it)

        # Return the result
        return ans

    # Function to determine order of
    # letters based on alien dictionary
    def findOrder(self, dict, N, K):

        # Initialise a graph of K nodes
        adj = [[] for _ in range(K)]

        # Compare the consecutive words
        for i in range(N - 1):

            s1 = dict[i]
            s2 = dict[i + 1]
            length = min(len(s1), len(s2))

            # Compare the pair of strings letter by
            # letter to identify the differentiating letter
            for ptr in range(length):

                # If the differentiating letter is found
                if s1[ptr] != s2[ptr]:

                    # Add the edge to the graph
                    adj[ord(s1[ptr]) - ord('a')].append(ord(s2[ptr]) - ord('a'))
                    break

        # Get the topological sort
        # of the graph formed
        topo = self.topoSort(K, adj)

        # To store the answer
        ans = ""

        for i in range(K):
            # Add the letter to the result
            ans += chr(ord('a') + topo[i])
            ans += ' '

        # Return the answer
        return ans

# TC: O(K+N).
# SC: O(K+N).
