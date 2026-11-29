"""
Boundary Traversal

Given a root of Binary Tree, perform the boundary traversal of the tree.

The boundary traversal is the process of visiting the boundary nodes of the
binary tree in the anticlockwise direction, starting from the root.

The boundary of a binary tree is the concatenation of the root, the left
boundary, the leaves ordered from left-to-right, and the reverse order of the
right boundary.

The left boundary is the set of nodes defined by the following:

The root node's left child is in the left boundary. If the root does not have a
left child, then the left boundary is empty.

If a node in the left boundary and has a left child, then the left child is in
the left boundary.

If a node is in the left boundary, has no left child, but has a right child,
then the right child is in the left boundary.

The leftmost leaf is not in the left boundary.

The right boundary is similar to the left boundary, except it is the right side
of the root's right subtree. Again, the leaf is not part of the right boundary,
and the right boundary is empty if the root does not have a right child.

Example 1:
    Input: root = [1, 2, 3, 4, 5, 6, 7, null, null, 8, 9]
    Diagram:
                        1
            ┌───────────┴─────┐
            2                 3
         ┌──┴─────┐        ┌──┴──┐
         4        5        6     7
               ┌──┴──┐
               8     9
    Output: [1, 2, 4, 8, 9, 6, 7, 3]
    Explanation:

Example 2:
    Input: root = [1, 2, null, 4, 9, 6, 5, 3, null, null, null, null, null, 7,
        8]
    Diagram:
                                 1
                  ┌──────────────┘
                  2
            ┌─────┴───────────┐
            4                 9
         ┌──┴──┐        ┌─────┘
         6     5        3
                     ┌──┴──┐
                     7     8
    Output: [1, 2, 4, 6, 5, 7, 8]
    Explanation:

Constraints:
    0 <= Number of Nodes <= 10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. Root 4 has children 2 and 6, with outer leaves 1 and 7.
    2. Walk the perimeter anticlockwise to get [4, 2, 1, 7, 6].

Source:
https://takeuforward.org/practice/dsa/boundary-traversal
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Collect left boundary, leaves, and reversed right boundary.
# Pattern: Treat leaves separately to avoid counting them twice.


class Solution:
    """
    Steps:
    - Collect left boundary, leaves, and reversed right boundary.
    - Treat leaves separately to avoid counting them twice.

    Related: Zig Zag or Spiral Traversal.
    """

    # Function to check if a node is a leaf
    def isLeaf(self, root):
        return not root.left and not root.right

    # Function to add the left boundary of the tree
    def addLeftBoundary(self, root, res):
        curr = root.left
        while curr:
            if not self.isLeaf(curr):
                res.append(curr.data)
            if curr.left:
                curr = curr.left
            else:
                curr = curr.right

    # Function to add the right boundary of the tree
    def addRightBoundary(self, root, res):
        curr = root.right
        temp = []
        while curr:
            if not self.isLeaf(curr):
                temp.append(curr.data)
            if curr.right:
                curr = curr.right
            else:
                curr = curr.left
        res.extend(temp[::-1])

    # Function to add the leaves of the tree
    def addLeaves(self, root, res):
        if self.isLeaf(root):
            res.append(root.data)
            return
        if root.left:
            self.addLeaves(root.left, res)
        if root.right:
            self.addLeaves(root.right, res)

    # Main function to perform the boundary traversal of the binary tree
    def boundary(self, root):
        res = []
        if not root:
            return res
        if not self.isLeaf(root):
            res.append(root.data)

        self.addLeftBoundary(root, res)
        self.addLeaves(root, res)
        self.addRightBoundary(root, res)

        return res

# TC: O(N).
# SC: O(N).
