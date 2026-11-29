"""
Construct a BT from Preorder and Inorder

Given two integer arrays preorder and inorder. Where preorder is the preorder
traversal of a binary tree and inorder is the inorder traversal of the same
tree.

Construct and return the binary tree using in-order and preorder arrays.

Example 1:
    Input: preorder = [3, 9, 20, 15, 7] , inorder = [9, 3, 15, 20, 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: [3, 9, 20, null, null, 15, 7]
    Explanation: The output tree is shown below.

Example 2:
    Input: preorder = [3, 4, 5, 6, 2, 9] , inorder = [5, 4, 6, 3, 2, 9]
    Diagram:
                  3
            ┌─────┴──┐
            4        2
         ┌──┴──┐     └──┐
         5     6        9
    Output: [3, 4, 2, 5, 6, null, 9]
    Explanation: The output tree is shown below.

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^4 <= Node.val <= 10^4
    All values in the given tree are unique.
    Each value of inorder also appears in preorder.
    Preorder is guaranteed to be the preorder traversal of the tree.
    Inorder is guaranteed to be the inorder traversal of the tree.

Worked example:
    1. Read root 4 from preorder [4, 2, 6].
    2. Split inorder [2, 4, 6] around 4 to form its left and right leaves.

Source:
https://takeuforward.org/practice/dsa/construct-a-bt-from-preorder-and-inorder
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Take the next preorder root and split the inorder segment.
# Pattern: A root's inorder index gives the two subtree bounds.


class Solution:
    """
    Steps:
    - Take the next preorder root and split the inorder segment.
    - A root's inorder index gives the two subtree bounds.

    Related: Requirements needed to construct a unique BT.
    """

    def buildTree(self, preorder, inorder):
        # Create a map to store indices
        # of elements in the inorder traversal
        inMap = {val: idx for idx, val in enumerate(inorder)}

        # Recursive helper function to build the tree
        def helper(preStart, preEnd, inStart, inEnd):
            # Base case: If the start indices
            # exceed the end indices, return null
            if preStart > preEnd or inStart > inEnd:
                return None

            # Create a new TreeNode with value
            # at the current preorder index
            root_val = preorder[preStart]
            root = TreeNode(root_val)

            # Find the index of the current root
            # value in the inorder traversal
            inRoot = inMap[root_val]

            # Calculate the number of
            # elements in the left subtree
            numsLeft = inRoot - inStart

            # Recursively build the left subtree
            root.left = (
                helper(preStart + 1, preStart + numsLeft, inStart, inRoot - 1)
            )

            # Recursively build the right subtree
            root.right = (
                helper(preStart + numsLeft + 1, preEnd, inRoot + 1, inEnd)
            )

            # Return the current root node
            return root

        # Call the helper function to build the tree
        return helper(0, len(preorder) - 1, 0, len(inorder) - 1)

    # Function to print the
    # inorder traversal of a tree
    def printInorder(self, root):
        if root:
            self.printInorder(root.left)
            print(root.data, end=" ")
            self.printInorder(root.right)

    # Function to print the
    # given list
    def printList(self, lst):
        print(" ".join(map(str, lst)))

# SC: O(N).
