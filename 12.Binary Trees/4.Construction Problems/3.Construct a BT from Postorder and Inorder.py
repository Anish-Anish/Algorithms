"""
Construct a BT from Postorder and Inorder

Given two integer arrays Postorder and Inorder. Where Postorder is the postorder
traversal of a binary tree and Inorder is the inorder traversal of the same
tree.

Construct and return the binary tree using the postorder and inorder arrays.

Example 1:
    Input: postorder = [9, 15, 7, 20, 3] , inorder = [9, 3, 15, 20, 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: [3, 9, 20, null, null, 15, 7]
    Explanation: The output tree is shown below.

Example 2:
    Input: postorder = [5, 6, 4, 9, 2, 3] , inorder = [5, 4, 6, 3, 2, 9]
    Diagram:
                  3
            ┌─────┴──┐
            4        2
         ┌──┴──┐     └──┐
         5     6        9
    Output: [3, 4, 2, 5, 6, null, 9]
    Explanation: The output tree is shown below.

Constraints:
    1 <= Number of Nodes <= 3000
    -10^4 <= Node.val <= 10^4
    All values in the given tree are unique.
    Each value of inorder also appears in postorder.
    Postorder is guaranteed to be the postorder traversal of the tree.
    Inorder is guaranteed to be the inorder traversal of the tree.

Worked example:
    1. Postorder [2, 6, 4] ends with root 4.
    2. Inorder [2, 4, 6] shows 2 goes left and 6 right.

Source:
https://takeuforward.org/practice/dsa/construct-a-bt-from-postorder-and-inorder
"""

from typing import List
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Take the last postorder root and split the inorder segment.
# Pattern: Postorder ends with the root of each subtree.


class Solution:
    """
    Steps:
    - Take the last postorder root and split the inorder segment.
    - Postorder ends with the root of each subtree.

    Related: Construct a BT from Preorder and Inorder.
    """

    def buildTree(self, inorder: List[int], postorder: List[int]) -> TreeNode:
        if len(inorder) != len(postorder):
            return None

        # Create a map to store the indices
        # of elements in the inorder traversal
        hm = {}
        for i, val in enumerate(inorder):
            hm[val] = i

        # Call the recursive function
        # to build the binary tree
        return self.buildTreePostIn(inorder, 0, len(inorder) - 1, postorder, 0,
                                    len(postorder) - 1, hm)

    # Recursive function to build a binary
    # tree from inorder and postorder traversals
    def buildTreePostIn(self, inorder: List[int], is_: int, ie: int,
                        postorder: List[int], ps: int, pe: int,
                        hm: dict) -> TreeNode:

        # Base case: If the subtree
        # is empty, return None
        if ps > pe or is_ > ie:
            return None

        # Create a new TreeNode
        # with the root value from postorder
        root = TreeNode(postorder[pe])

        # Find the index of the root
        # value in inorder traversal
        inRoot = hm[postorder[pe]]

        # Number of nodes in the left subtree
        numsLeft = inRoot - is_

        # Recursively build the
        # left and right subtrees
        root.left = self.buildTreePostIn(inorder, is_, inRoot - 1, postorder,
                                         ps, ps + numsLeft - 1, hm)

        root.right = self.buildTreePostIn(inorder, inRoot + 1, ie, postorder,
                                          ps + numsLeft, pe - 1, hm)

        # Return the root of
        # the constructed subtree
        return root
