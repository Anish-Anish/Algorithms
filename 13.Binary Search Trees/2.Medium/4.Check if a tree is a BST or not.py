"""
Check if a tree is a BST or not

Given the root node of a binary tree. Return true if the given binary tree is a
binary search tree(BST) else false.

A valid BST is defined as follows:

The left subtree of a node contains only nodes with key strictly less than the
node's key.

The right subtree of a node contains only nodes with key strictly greater than
the node's key.

Both the left and right subtrees must also be binary search trees.

Example 1:
    Input: root = [5, 3, 6, 2, 4, null, 7]
    Diagram:
                  5
            ┌─────┴──┐
            3        6
         ┌──┴──┐     └──┐
         2     4        7
    Output: true
    Explanation:
        Below is image of the given tree.

Example 2:
    Input: root = [5, 3, 6, 4, 2, null, 7]
    Diagram:
                  5
            ┌─────┴──┐
            3        6
         ┌──┴──┐     └──┐
         4     2        7
    Output: false
    Explanation:
        Below is image of the given tree.
        The node 4 and node 2 violates the BST rule of smaller to left and
        larger to right.

Constraints:
    1 <= Number of Nodes <= 10^4
    -2^31 <= Node.val <= 2^31 - 1

Worked example:
    1. Root 4 has left child 2 whose right child is 5.
    2. The 5 is under root 4's left side and violates its upper bound. Return
       false.

Source:
https://takeuforward.org/practice/dsa/check-if-a-tree-is-a-bst-or-not
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Propagate allowed key bounds through the tree.
# Pattern: The correct bound can come from an ancestor, not just a parent.


class Solution:
    """
    Steps:
    - Define a range for each node, every node must satisfy a range of valid
      values. The root node is initially allowed to have any value within the
      range from negative infinity to positive infinity.
    - Start with the root node and ensure its value is within the defined range.
    - Ensure that each node’s value falls within its updated range. Recursively
      apply the same checks to the left and right children of each node.

    Related: Kth Smallest and Largest element in BST.
    """

    def isBST(self, root):
        # Helper function to validate the BST
        def validate(node, min_val, max_val):
            # Base case: if the node is None, return True
            if not node:
                return True

            # Check if the node's value falls within the valid range
            if node.data <= min_val or node.data >= max_val:
                return False

            # Recursively validate the left subtree
            # Update the max value to the current node's value
            left_is_valid = validate(node.left, min_val, node.data)

            # Recursively validate the right subtree
            # Update the min value to the current node's value
            right_is_valid = validate(node.right, node.data, max_val)

            # Both subtrees must be valid for the tree to be a BST
            return left_is_valid and right_is_valid

        # Initial call with the full range of values
        return validate(root, float('-inf'), float('inf'))

# TC: O(N).
# SC: O(N).
