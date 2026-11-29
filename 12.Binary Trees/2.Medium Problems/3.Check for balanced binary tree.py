"""
Check for balanced binary tree

Given a binary tree root, find if it is height-balanced or not.

A tree is height-balanced if the difference between the heights of left and
right subtrees is not more than one for all nodes of the tree.

Example 1:
    Input: [3, 9, 20, null, null, 15, 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: Yes
    Explanation:

Example 2:
    Input: [1, 2, null, null, 3]
    Diagram:
               1
         ┌─────┘
         2
         └──┐
            3
    Output: No
    Explanation:

Constraints:
    0 <= Number of Nodes <= 10^5
    1 <= Node.val <= 10^5

Worked example:
    1. Take 4 with left child 2 and 2 with left child 1.
    2. At 4 the left height is 2 and the right height is 0. Return false.

Source:
https://takeuforward.org/practice/dsa/check-for-balanced-binary-tree
"""

class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class TreeNodeOptimal1:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# =====================================================
# Brute:
# Approach: Compute subtree heights and check their difference.
# Pattern: Balance must hold at every node, so propagate a failing subtree.


class SolutionBrute:
    """
    Steps:
    - Compute subtree heights and check their difference.
    - Balance must hold at every node, so propagate a failing subtree.

    Related: Check if two trees are identical or not.
    """

    # Helper function to calculate height of a tree
    def height(self, root):
        # Base case: if root is null, height is 0
        if root is None:
            return 0
        # Height = 1 + max height of left and right subtrees
        return 1 + max(self.height(root.left), self.height(root.right))

    # Function to check if the tree is balanced
    def isBalanced(self, root):
        # Base case: an empty tree is balanced
        if root is None:
            return True

        # Find the height of left and right subtrees
        leftHeight = self.height(root.left)
        rightHeight = self.height(root.right)

        # Check if current node is balanced
        if abs(leftHeight - rightHeight) > 1:
            return False

        # Recursively check if left and right subtrees are balanced
        return self.isBalanced(root.left) and self.isBalanced(root.right)

# TC: O(N^2).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Compute subtree heights and check their difference.
# Pattern: Balance must hold at every node, so propagate a failing subtree.


class Solution:
    """
    Steps:
    - Compute subtree heights and check their difference.
    - Balance must hold at every node, so propagate a failing subtree.

    Related: Check if two trees are identical or not.
    """

    def isBalanced(self, root):
        # Function to check if the tree is balanced
        def dfsHeight(root):
            # Base case: if the current node is None,
            # return 0 (height of an empty tree)
            if not root:
                return 0

            # Recursively calculate the height of the left subtree
            leftHeight = dfsHeight(root.left)
            # If the left subtree is unbalanced,
            # propagate the unbalance status
            if leftHeight == -1:
                return -1

            # Recursively calculate the height of the right subtree
            rightHeight = dfsHeight(root.right)
            # If the right subtree is unbalanced,
            # propagate the unbalance status
            if rightHeight == -1:
                return -1

            # Check if the difference in height between left and right subtrees
            # is greater than 1
            # If it's greater, the tree is unbalanced,
            # return -1 to propagate the unbalance status
            if abs(leftHeight - rightHeight) > 1:
                return -1

            # Return the maximum height of left and right subtrees, adding 1 for
            # the current node
            return max(leftHeight, rightHeight) + 1

        # Check if the tree's height difference between subtrees is less than 2
        # If not, return False; otherwise, return True
        return dfsHeight(root) != -1

# TC: O(N).
# SC: O(N).
