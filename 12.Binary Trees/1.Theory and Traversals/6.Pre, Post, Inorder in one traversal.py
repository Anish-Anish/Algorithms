"""
Pre, Post, Inorder in one traversal

Given a binary tree with root node. Return the In-order,Pre-order and Post-order
traversal of the binary tree.

Example 1:
    Input: root = [1, 3, 4, 5, 2, 7, 6 ]
    Diagram:
                  1
            ┌─────┴─────┐
            3           4
         ┌──┴──┐     ┌──┴──┐
         5     2     7     6
    Output: [ [5, 3, 2, 1, 7, 4, 6] , [1, 3, 5, 2, 4, 7, 6] , [5, 2, 3, 7, 6, 4,
        1] ]
    Explanation: The In-order traversal is [5, 3, 2, 1, 7, 4, 6].
        The Pre-order traversal is [1, 3, 5, 2, 4, 7, 6].
        The Post-order traversal is [5, 2, 3, 7, 6, 4, 1].

Example 2:
    Input: root = [1, 2, 3, null, null, null, 6 ]
    Diagram:
            1
         ┌──┴──┐
         2     3
               └──┐
                  6
    Output: [ [2, 1, 3, 6] , [1, 2, 3, 6] , [2, 6, 3, 1] ]
    Explanation: The In-order traversal is [2, 1, 3, 6].
        The Pre-order traversal is [1, 2, 3, 6].
        The Post-order traversal is [2, 6, 3, 1].

Constraints:
    1 <= Number of Nodes <= 10^5
    0 <= Node.val <= 10^5

Worked example:
    1. For root 4 with children 2 and 6, entering 4 records it in preorder.
    2. After finishing its left subtree, put 4 in inorder. After its right
       subtree, put 4 in postorder.

Source:
https://takeuforward.org/practice/dsa/pre%2C-post%2C-inorder-in-one-traversal
"""

from typing import List

class TreeNode:
    def __init__(self, val: int):
        self.data = val
        self.left = None
        self.right = None

# =====================================================
# Solution:
# Approach: Use stack states for entering and leaving each node.
# Pattern: The three DFS orders differ only in when a node is recorded.


class Solution:
    """
    Steps:
    - If the state is 1 (Preorder), add the node's data to the Preorder vector,
      change the state to 2 (Inorder) and push the node back onto the stack. If
      the node has a left child, push it onto the stack with a state of 1.
    - If the state is 2 (Inorder), add the node's data to the Inorder vector.
      change the state to 3 (Postorder) and push the node back onto the stack.
      If the node has a right child, push it onto the stack with a state of 1.
    - If the state is 3 (Postorder), Add the node's data to the Postorder
      vector. Return the vectors containing the Preorder, Inorder, and Postorder
      traversals.

    Related: Level Order Traversal.
    """

    def tree_traversal(self, root: TreeNode):
        # Lists to store the traversals
        pre, in_order, post = [], [], []

        # If the tree is empty, return empty traversals
        if root is None:
            return [pre, in_order, post]

        # Stack to maintain nodes and their traversal state
        stack = [(root, 1)]

        while stack:
            # Get the top element from the stack
            node, state = stack.pop()

            # Process the node based on its state
            if state == 1:
                # Preorder: Add node data
                pre.append(node.data)
                # Change state to 2 (inorder) for this node
                stack.append((node, 2))

                # Push left child onto the stack for processing
                if node.left:
                    stack.append((node.left, 1))
            elif state == 2:
                # Inorder: Add node data
                in_order.append(node.data)
                # Change state to 3 (postorder) for this node
                stack.append((node, 3))

                # Push right child onto the stack for processing
                if node.right:
                    stack.append((node.right, 1))
            else:
                # Postorder: Add node data
                post.append(node.data)

        # Return the traversals as a list of lists
        return [in_order, pre, post]

# TC: O(3N).
# SC: O(4N).
