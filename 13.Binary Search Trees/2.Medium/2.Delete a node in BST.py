"""
Delete a node in BST

Given the root node of a binary search tree (BST) and a value key. Return the
root node of the BST after the deletion of the node with the given key value.

Note: As there can be many correct answers, the compiler returns true if the
answer is correct, otherwise false.

Example 1:
    Input: root = [5, 3, 6, 2, 4, null, 7] , key = 3
    Diagram:
                  5
            ┌─────┴──┐
            3        6
         ┌──┴──┐     └──┐
         2     4        7
    Output: [5, 4, 6, 2, null, null, 7]
    Explanation:
        Below is image of the original BST
        Below is image where the node 3 is deleted

Example 2:
    Input: root = [5, 3, 6, 2, 4, null, 7] , key = 0
    Output: [5, 3, 6, 2, 4, null, 7]
    Explanation:
        The tree does not have node with value 0.

Constraints:
    1 <= Number of nodes <= 10^4
    -10^8 <= Node.val <= 10^8
    All values in tree are unique.
    -10^8 <= key <= 10^8

Worked example:
    1. Delete 2 from root 4 with children 2 and 6, where 2 has one child 1.
    2. Attach 1 directly as the left child of 4.

Source:
https://takeuforward.org/practice/dsa/delete-a-node-in-bst
"""

class TreeNode:
    def __init__(self, x):
        self.data = x
        self.left = None
        self.right = None

# =====================================================
# Solution:
# Approach: Find the key and reconnect its surviving subtrees.
# Pattern: Deleting a node must preserve the inorder ordering.


class Solution:
    """
    Steps:
    - Implement a helper function, connector, to manage the replacement of a
      node with one or two children.
    - If the node has no left child, return the right child. This effectively
      removes the node while preserving the right subtree.
    - If the node has no right child, return the left child. This preserves the
      left subtree while removing the node.

    Related: Insert a given node in BST.
    """

    # Helper function to connect subtrees after deleting a node
    def connector(self, root):
        # If the node has no left child, return the right subtree.
        # This effectively removes the node by bypassing it with its right
        # child.
        if not root.left:
            return root.right

        # If the node has no right child, return the left subtree.
        # This effectively removes the node by bypassing it with its left child.
        elif not root.right:
            return root.left

        # If the node has both left and right children, handle the case as
        # follows:
        # 1. Save the left subtree in a temporary variable.
        # 2. Find the leftmost node in the right subtree.
        # 3. Attach the left subtree to the leftmost node in the right subtree.
        leftchild = root.left
        leftmost_child_in_right_subtree = root.right

        # Traverse to the leftmost node in the right subtree.
        while leftmost_child_in_right_subtree.left:
            leftmost_child_in_right_subtree = (
                leftmost_child_in_right_subtree.left
            )

        # Attach the left subtree to the leftmost node in the right subtree.
        leftmost_child_in_right_subtree.left = leftchild

        # Return the right subtree as the new root of the modified tree.
        return root.right

    # Function to delete a node with a specific key from the binary search tree.
    def deleteNode(self, root, key):
        # If the tree is empty, there is nothing to delete.
        if root is None:
            return None

        # If the node to be deleted is the root node, use the connector
        # function.
        if root.data == key:
            return self.connector(root)

        # Traverse the tree to find the node to be deleted.
        node = root
        while node:
            # If the key to be deleted is smaller than the current node's data,
            # move to the left subtree.
            if node.data > key:
                # If the left child is the node to be deleted, update the left
                # child.
                if node.left and node.left.data == key:
                    node.left = self.connector(node.left)
                    break
                else:
                    node = node.left

            # If the key to be deleted is larger than the current node's data,
            # move to the right subtree.
            else:
                # If the right child is the node to be deleted, update the right
                # child.
                if node.right and node.right.data == key:
                    node.right = self.connector(node.right)
                    break
                else:
                    node = node.right

        # Return the modified tree with the node deleted.
        return root

# TC: O(H).
# SC: O(1).
