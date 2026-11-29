"""
Level Order Traversal

Given the root of a binary tree, return the level order traversal of its nodes'
values. (i.e., from left to right, level by level).

Example 1:
    Input: root = [3, 9, 20, null, null, 15, 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: [ [3] , [9, 20] , [15, 7] ]
    Explanation:

Example 2:
    Input: root = [1, 4, null, 4, 2]
    Diagram:
                  1
            ┌─────┘
            4
         ┌──┴──┐
         4     2
    Output: [ [1] , [4] , [4, 2] ]
    Explanation:

Constraints:
    0 <= Number of Nodes <= 2000
    -1000 <= Node.val <= 2000

Worked example:
    1. Start with root 4 and enqueue children 2 and 6.
    2. The first level is [4], and the next is [2, 6].

Source:
https://takeuforward.org/practice/dsa/level-order-traversal
"""

from collections import deque

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Queue-Based Approach:
# Approach: Use a queue to visit one level at a time.
# Pattern: BFS separates nodes by distance from the root.


class Solution:
    """
    Steps:
    - To perform a level-order traversal iteratively, follow these steps.
    - Start by initializing an empty queue to hold nodes as we traverse the tree
      level by level.
    - Enqueue the root node into the queue. If the tree is empty, return an
      empty 2D vector immediately.

    Related: Postorder Traversal.
    """

    # Function to perform level-order traversal of a binary tree
    def levelOrder(self, root):
        # Create a list to store levels
        ans = []
        if not root:
            # If the tree is empty, return an empty list
            return ans

        # Create a queue to store nodes for level-order traversal
        q = deque([root])

        while q:
            # Create a list to store nodes at the current level
            level = []
            for _ in range(len(q)):
                # Get the front node from the queue
                node = q.popleft()
                # Add the node value to the current level list
                level.append(node.data)

                # Enqueue the child nodes if they exist
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            # Add the current level to the answer list
            ans.append(level)
        # Return the level-order traversal of the tree
        return ans

# TC: O(N).
# SC: O(N).
