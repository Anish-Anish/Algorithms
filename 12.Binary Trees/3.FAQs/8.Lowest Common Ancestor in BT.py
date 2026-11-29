"""
Lowest Common Ancestor in BT

Given a root of binary tree, find the lowest common ancestor (LCA) of two given
nodes (p, q) in the tree.

The lowest common ancestor is defined between two nodes p and q as the lowest
node in T that has both p and q as descendants (where we allow a node to be a
descendant of itself).

Note: Return the TreeNode itself, not its value.

Example 1:
    Input: root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4] , p = 5, q = 1
    Diagram:
                        3
            ┌───────────┴─────┐
            5                 1
         ┌──┴─────┐        ┌──┴──┐
         6        2        0     8
               ┌──┴──┐
               7     4
    Output: 3
    Explanation:

Example 2:
    Input: root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4] , p = 5, q = 4
    Diagram:
                        3
            ┌───────────┴─────┐
            5                 1
         ┌──┴─────┐        ┌──┴──┐
         6        2        0     8
               ┌──┴──┐
               7     4
    Output: 5
    Explanation:

Constraints:
    2 <= Number of Nodes <= 10^5
    -10^6 <= node.val <= 10^6
    All values in tree are unique.

Worked example:
    1. With root 4 and children 2 and 6, find one target on each side.
    2. Their first common ancestor is 4.

Source:
https://takeuforward.org/practice/dsa/lca-in-bt
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Search both branches and return the first split point.
# Pattern: Targets found on opposite branches meet at that node.


class Solution:
    """
    Steps:
    - Perform a recursive search in the left subtree to find the nodes x and y.
      This involves calling the LCA function on the left child of the current
      root.
    - Similarly, perform a recursive search in the right subtree. This entails
      calling the LCA function on the right child of the current root.
    - If only one of the subtree searches returns a non-null result, it
      indicates that both target nodes are located within the same subtree. In
      this case, return the non-null result, which represents the LCA found in
      that subtree.

    Related: Print root to leaf path in BT.
    """

    def lowestCommonAncestor(self, root, p, q):
        # Base case
        if root is None or root == p or root == q:
            return root

        # Search in left and right subtrees
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # Result
        if left is None:
            return right
        elif right is None:
            return left
        else: # Both left and right are not null, we found our result
            return root

# TC: O(N).
# SC: O(N).
