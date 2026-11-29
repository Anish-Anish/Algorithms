"""
Search in BST

Given the root of a binary search tree (BST) and an integer val.

Find the node in the BST that the node's value equals val and return the subtree
rooted with that node. If such a node does not exist, return null.

Example 1:
    Input: root = [4, 2, 7, 1, 3] , val = 2
    Diagram:
                  4
            ┌─────┴──┐
            2        7
         ┌──┴──┐
         1     3
    Output: [2, 1, 3]
    Explanation:

Example 2:
    Input: root = [4, 2, 7, 1, 3] , val = 5
    Diagram:
                  4
            ┌─────┴──┐
            2        7
         ┌──┴──┐
         1     3
    Output: []
    Explanation:

Constraints:
    1 <= Number of Nodes <= 5000
    1 <= Node.val <= 10^7
    1 <= val <= 10^7
    All nodes values in BST are unique.

Worked example:
    1. Search for 6 at root 4 with children 2 and 6.
    2. Because 6 is larger, move right and find the target.

Source:
https://takeuforward.org/practice/dsa/search-in-bst
"""

class TreeNode(object):
     def __init__(self, val=0, left=None, right=None):
         self.data = val
         self.left = left
         self.right = right

# =====================================================
# Solution:
# Approach: Walk left or right using the BST ordering.
# Pattern: A comparison with the current key rules out one entire subtree.


class Solution:
    """
    Steps:
    - Initiate a traversal of the tree using a while loop, conditioned on the
      root being non-NULL and the root's data not matching X.
    - If the root's data is less than X, shift the focus to the right child of
      the root.
    - If the root's data exceeds X, redirect the search to the left child of the
      root.

    Related: Floor and Ceil in a BST.
    """

    def searchBST(self, root, val):
        # Traverse the tree until we find the node
        # with the given value or reach the end
        while root is not None and root.data != val:
            # Move to the left or right child
           # depending on the value comparison
            root = root.left if root.data > val else root.right
        # Return the found node or None if not found
        return root

# TC: O(log2(N)).
# SC: O(1).
