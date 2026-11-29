"""
Right/Left View of BT

Assuming standing on the right side of a binary tree and given its root, return
the values of the nodes visible, arranged from top to bottom.

Example 1:
    Input: root = [1, 2, 3, null, 5, null, 4]
    Diagram:
               1
         ┌─────┴──┐
         2        3
         └──┐     └──┐
            5        4
    Output: [1, 3, 4]
    Explanation:

Example 2:
    Input: root = [1, 2, 3, 6, 5, 8, 4]
    Diagram:
                  1
            ┌─────┴─────┐
            2           3
         ┌──┴──┐     ┌──┴──┐
         6     5     8     4
    Output: [1, 3, 4]
    Explanation:

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. For root 4 with children 2 and 6, both views start with 4.
    2. The left view then takes 2, and the right view takes 6.

Source:
https://takeuforward.org/practice/dsa/right-left-view-of-bt
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Brute:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBrute:
    """
    Steps:
    - Initialize an empty queue for storing nodes during traversal and a 2D
      array (or vector of vectors) for the level order traversal.
    - If the tree is empty, return the empty 2D array and enqueue the root node
      into the queue.
    - While the queue is not empty.

    Related: Bottom view of BT.
    """

    # Function to return the Right view of the binary tree
    def rightSideView(self, root):
        res = []

        # Get the level order traversal of the tree
        levelTraversal = self.levelOrder(root)

        # Iterate through each level and add the last element to the result
        for level in levelTraversal:
            res.append(level[-1])

        return res

    # Function to return the Left view of the binary tree
    def leftSideView(self, root):
        res = []

        # Get the level order traversal of the tree
        levelTraversal = self.levelOrder(root)

        # Iterate through each level and add the first element to the result
        for level in levelTraversal:
            res.append(level[0])

        return res

    # Function that returns the level order traversal of a Binary tree
    def levelOrder(self, root):
        ans = []

        # Return an empty list if the tree is empty
        if not root:
            return ans

        # Use a queue to perform level order traversal
        q = deque([root])

        while q:
            size = len(q)
            level = []

            # Process each node in the current level
            for i in range(size):
                top = q.popleft()
                level.append(top.data)

                # Enqueue the left child if it exists
                if top.left:
                    q.append(top.left)

                # Enqueue the right child if it exists
                if top.right:
                    q.append(top.right)

            # Add the current level to the result
            ans.append(level)

        return ans

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Pick the first or last node seen at each depth.
# Pattern: A side view is one extremal node per level.


class Solution:
    """
    Steps:
    - Pick the first or last node seen at each depth.
    - A side view is one extremal node per level.

    Related: Bottom view of BT.
    """

    # Function to return the Right view of the binary tree
    def rightSideView(self, root):
        res = []

        # Call the recursive function to populate the right-side view
        self.recursionRight(root, 0, res)

        return res

    # Function to return the Left view of the binary tree
    def leftSideView(self, root):
        res = []

        # Call the recursive function to populate the left-side view
        self.recursionLeft(root, 0, res)

        return res

    # Recursive function to traverse the binary tree and populate the left-side
    # view
    def recursionLeft(self, root, level, res):
        # Check if the current node is NULL
        if root is None:
            return

        # Check if the size of the result list is equal to the current level
        if len(res) == level:
            # If equal, add the value of the current node to the result list
            res.append(root.data)

        # Recursively call the function for the left child with an increased
        # level
        self.recursionLeft(root.left, level + 1, res)

        # Recursively call the function for the right child with an increased
        # level
        self.recursionLeft(root.right, level + 1, res)

    # Recursive function to traverse the binary tree and populate the right-side
    # view
    def recursionRight(self, root, level, res):
        # Check if the current node is NULL
        if root is None:
            return

        # Check if the size of the result list is equal to the current level
        if len(res) == level:
            # If equal, add the value of the current node to the result list
            res.append(root.data)

        # Recursively call the function for the right child with an increased
        # level
        self.recursionRight(root.right, level + 1, res)

        # Recursively call the function for the left child with an increased
        # level
        self.recursionRight(root.left, level + 1, res)

# TC: O(N).
# SC: O(H).
