"""
Check if two trees are identical or not

Given the roots of two binary trees p and q, write a function to check if they
are the same or not.

Two binary trees are considered the same if they are structurally identical, and
the nodes have the same value.

Example 1:
    Input: p = [1, 2, 3] , q = [1, 2, 3]
    Diagram:
        p:
            1
         ┌──┴──┐
         2     3
        q:
            1
         ┌──┴──┐
         2     3
    Output: true
    Explanation: Both trees images are shown below

Example 2:
    Input: p = [1, 2, 1] , q = [1, 1, 2]
    Diagram:
        p:
            1
         ┌──┴──┐
         2     1
        q:
            1
         ┌──┴──┐
         1     2
    Output: false
    Explanation: Both trees images are shown below

Constraints:
    0 <= Number of Nodes <= 100
    -10^4 <= Node.val <= 10^4

Worked example:
    1. Compare two trees rooted at 4. Their left nodes have values 2 and 3.
    2. The mismatch makes the trees unequal even though the roots match.

Source:
https://takeuforward.org/practice/dsa/check-if-two-trees-are-identical-or-not
"""

class TreeNode:
# Definition of a binary tree node
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Compare corresponding nodes and shapes recursively.
# Pattern: Equality requires a matching value and both matching subtrees.


class Solution:
    """
    Steps:
    - Recursively compare the left subtree of p with the left subtree of q and
      the right subtree of p with the right subtree of q. At each step, ensure
      that both the structure (presence of children) and the node values match.
    - If all recursive checks for the left and right subtrees return true, then
      the trees are identical; otherwise, if any check fails, the trees are not
      identical. The final result will depend on the outcome of these recursive
      checks.

    Related: Maximum Depth in BT.
    """

    def isSameTree(self, p, q):
        # If both nodes are null, the trees are the same
        if not p and not q:
            return True

        # If one of the nodes is null, the trees are not the same
        if not p or not q:
            return False

        # If the values of the nodes are different, the trees are not the same
        if p.data != q.data:
            return False

        # Recursively check the left and right subtrees
        return (
            self.isSameTree(p.left, q.left) and self.isSameTree(p.right,
            q.right)
        )

# TC: O(N).
# SC: O(h).
