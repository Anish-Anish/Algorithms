"""
Morris Preorder Traversal

Given root of binary tree, return the preorder traversal of the binary tree.

Morris preorder Traversal is a tree traversal algorithm aiming to achieve a
space complexity of O(1) without recursion or an external data structure.

Example 1:
    Input: root = [1, 4, null, 4, 2]
    Diagram:
                  1
            ┌─────┘
            4
         ┌──┴──┐
         4     2
    Output: [1, 4, 4, 2]
    Explanation:

Example 2:
    Input: root = [1]
    Output: [1]
    Explanation: Only root node is present.

Constraints:
    1 <= Number of Nodes <= 100
    -100 Node.val <= 100

Worked example:
    1. For root 4 with children 2 and 6, visit 4 before threading to explore 2.
    2. Remove the thread on return and visit 6. The order is [4, 2, 6].

Source:
https://takeuforward.org/practice/dsa/morris-preorder-traversal-
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Use temporary threads and emit on first encounter.
# Pattern: Preorder records a node before entering its left subtree.


class Solution:
    """
    Steps:
    - Begin by initializing a pointer, current, to traverse the tree, and set it
      to the root node of the binary tree.
    - Perform the traversal while current is not null.
    - If the current node does not have a left child, print the value of the
      current node and move to its right child.

    Related: Morris Inorder Traversal.
    """

    def preorder(self, root):
        # List to store the preorder traversal result
        preorder = []

        # Pointer to the current node, starting with the root
        cur = root

        # Iterate until the current node becomes None
        while cur:
            # If the current node has no left child
            # Add the value of the current node to the preorder list
            if not cur.left:
                preorder.append(cur.data)
                # Move to the right child
                cur = cur.right
            else:
            # If the current node has a left child
            # Create a pointer to traverse to the rightmost node in the left
            # subtree
                prev = cur.left

            # Traverse to the rightmost node in the left subtree
            # or until we find a node whose right child is not yet processed
                while prev.right and prev.right != cur:
                    prev = prev.right

            # If the right child of the rightmost node is null
            # Set the right child of the rightmost node to the current node
            # Add the value of the current node to the preorder list and
            # move to the left child

                if not prev.right:
                    prev.right = cur
                    preorder.append(cur.data)
                    cur = cur.left

            # If the right child of the rightmost node is not null
            # Reset the right child to null
                else:
                    prev.right = None
                    cur = cur.right

        # Return the resulting preorder traversal list
        return preorder

# TC: O(2N).
# SC: O(1).
