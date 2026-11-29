"""
Check for symmetrical BTs

Given the root of a binary tree, check whether it is a mirror of itself (i.e.,
symmetric around its center).

Example 1:
    Input: root = [1, 2, 2, 3, 4, 4, 3]
    Diagram:
                  1
            ┌─────┴─────┐
            2           2
         ┌──┴──┐     ┌──┴──┐
         3     4     4     3
    Output: true
    Explanation:

Example 2:
    Input: root = [1, 2, 2, null, 3, null, 3]
    Diagram:
               1
         ┌─────┴──┐
         2        2
         └──┐     └──┐
            3        3
    Output: false
    Explanation: When a straight line is drawn through the root node and the
        tree is folded around it, the rightmost node 3 is overlapped with null
        node and the node 3 present at left of root node is overlapped with null
        nodes.
        So both node 3 in tree does not show symmetric behaviour.

Constraints:
    1<= Number of Nodes <= 10^4
    -100 <= Node.val <= 100

Worked example:
    1. Give root 4 two children with value 2. Put a leaf 1 on the far left and
       far right.
    2. The mirrored pairs match, so the tree is symmetric.

Source:
https://takeuforward.org/practice/dsa/check-for-symmetrical-bts
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Compare left and right subtrees in mirror order.
# Pattern: Mirrors pair a left child with the other side's right child.


class Solution:
    """
    Steps:
    - Compare left and right subtrees in mirror order.
    - Mirrors pair a left child with the other side's right child.

    Related: Maximum path sum.
    """

    def is_symmetric(self, root):
        if not root:
            return True # An empty tree is symmetric
        return self.symmetry(root.left, root.right)

    def symmetry(self, left, right):
        if not left and not right:
            return True # Both nodes are null, so symmetric

        if not left or not right:
            return False # One of the nodes is null, so not symmetric

        if left.data != right.data:
            # The values of the nodes do not match, so not symmetric
            return False

        # Recursively check the children of the nodes
        return (
            self.symmetry(left.left, right.right) and self.symmetry(left.right,
            right.left)
        )

# TC: O(N).
# SC: O(h).
