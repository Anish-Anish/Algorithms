"""
Requirements needed to construct a unique BT

Given a pair of tree traversal, return true if a unique binary tree can be
constructed otherwise false. Each traversal is represented with integer: 1 ->
Preorder , 2 -> Inorder , 3 -> Postorder.

Example 1:
    Input: 1 2
    Output: true
    Explanation: Answer is True.
        It is possible to construct a unique binary tree. This is because the
        preorder traversal provides the root of the tree, and the inorder
        traversal helps determine the left and right subtrees.

Example 2:
    Input: 2 2
    Output: false
    Explanation: Two inorder traversals are insufficient to uniquely determine a
        binary tree.

Constraints:
    1 <= a, b <= 3

Worked example:
    1. Preorder [4, 2, 6] identifies 4 as root and inorder [2, 4, 6] fixes the
       partition.
    2. The unique result has left child 2 and right child 6.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Binary Trees / Construction Problems
"""

# =====================================================
# Solution:
# Approach: Check whether the pair includes inorder and a root-defining.
# Pattern: Inorder separates left from right once the root is known.


class Solution:
    """
    Steps:
    - Check whether the pair includes inorder and a root-defining traversal.
    - Inorder separates left from right once the root is known.

    Related: Construct a BT from Preorder and Inorder.
    """

    # Method to check if a unique binary tree can be constructed
    def unique_binary_tree(self, a, b):
        # Return false if both traversals are the same
       #  or if they are preorder and postorder
        return not (a == b or (a == 1 and b == 3) or (a == 3 and b == 1))
