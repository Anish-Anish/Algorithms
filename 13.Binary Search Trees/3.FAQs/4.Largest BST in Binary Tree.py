"""
Largest BST in Binary Tree

Given a root of Binary Tree, where the nodes have integer values. Return the
size of the largest subtree of the binary tree which is also a BST.

A binary search tree (BST) is a binary tree data structure which has the
following properties.

The left subtree of a node contains only nodes with data less than the node’s
data.

The right subtree of a node contains only nodes with data greater than the
node’s data.

Both the left and right subtrees must also be binary search trees.

Example 1:
    Input: root = [2, 1, 3]
    Diagram:
            2
         ┌──┴──┐
         1     3
    Output: 3
    Explanation:
        The given complete binary tree is a BST consisting of 3 nodes.

Example 2:
    Input: root = [10, null, 20, null, 30, null, 40, null, 50]
    Diagram:
         10
          └───┐
             20
              └───┐
                 30
                  └───┐
                     40
                      └───┐
                         50
    Output: 5
    Explanation:
        If we consider the node 10 as root node then it forms the largest BST.

Constraints:
    1 <= Number of Nodes <= 10^4
    1 <= Node.val <= 10^5

Worked example:
    1. Root 4 with children 2 and 6 satisfies the ordering on both sides.
    2. The whole subtree has size 3, which is the largest BST here.

Source:
https://takeuforward.org/practice/dsa/largest-bst-in-binary-tree
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Brute:
# Approach: Combine subtree validity, extrema, and size bottom up.
# Pattern: A BST can grow through a parent only if both child bounds fit.


class SolutionBrute:
    """
    Steps:
    - Define a function isValidBST that checks if a given subtree rooted at a
      node is a valid BST by performing a recursive traversal with range
      constraints.
    - Initialize a variable maxSize to 0 to keep track of the maximum size of
      any valid BST subtree found. Recursively traverse each node of the given
      binary tree.
    - At each node, use the isValidBST function to check if the subtree rooted
      at that node is a valid BST. If it is, calculate the size of this subtree
      and update maxSize if this size is larger than the current maxSize.

    Related: Correct BST with two nodes swapped.
    """

    def largestBST(self, root):
        # Helper function to validate BST and get the size of the subtree.
        def isBSTAndSize(node, minValue, maxValue):
            # Base case: if node is None, it is a valid BST of size 0.
            if not node:
                return (0, True, float('inf'), float('-inf'))

            # Recursively check the left and right subtrees.
            leftSize, isLeftBST, leftMin, leftMax = (
                isBSTAndSize(node.left, minValue, node.data)
            )
            rightSize, isRightBST, rightMin, rightMax = (
                isBSTAndSize(node.right, node.data, maxValue)
            )

            # Check if the current node is a valid BST node.
            if isLeftBST and isRightBST and leftMax < node.data < rightMin:
                # Current subtree is a valid BST, calculate its size.
                size = leftSize + rightSize + 1
                # Return size, isBST, min value, and max value for the current
                # subtree.
                return (
                    (size, True, min(node.data, leftMin), max(node.data,
                    rightMax))
                )
            else:
                # Current subtree is not a valid BST, return the size of the
                # largest valid BST found so far.
                return (
                    (max(leftSize, rightSize), False, float('-inf'),
                    float('inf'))
                )

        # Initialize the function to call
        return isBSTAndSize(root, float('-inf'), float('inf'))[0]

# TC: O(N).
# SC: O(H).

# =====================================================
# Optimal:
# Approach: Combine subtree validity, extrema, and size bottom up.
# Pattern: A BST can grow through a parent only if both child bounds fit.


class Solution:
    """
    Steps:
    - Define a NodeValue class to store the following information about each
      subtree.
    - MinNode: Minimum value of the subtree.
    - MaxNode: Maximum value of the subtree.

    Related: Correct BST with two nodes swapped.
    """

    # Helper class to store information about a subtree.
    class NodeValue:
        def __init__(self, minNode, maxNode, maxSize):
            self.minNode = minNode
            self.maxNode = maxNode
            self.maxSize = maxSize

    # Helper function to recursively find the largest BST subtree.
    def largestBSTSubtreeHelper(self, node):
        # Base case: if the node is null, return a default NodeValue.
        if not node:
            return self.NodeValue(float('inf'), float('-inf'), 0)

        # Recursively get values from the left and right subtrees.
        left = self.largestBSTSubtreeHelper(node.left)
        right = self.largestBSTSubtreeHelper(node.right)

        # Check if the current node is a valid BST node.
        if left.maxNode < node.data < right.minNode:
            # Current subtree is a valid BST.
            return self.NodeValue(
                min(node.data, left.minNode),
                max(node.data, right.maxNode),
                left.maxSize + right.maxSize + 1
            )

        # Current subtree is not a valid BST.
        return (
            self.NodeValue(float('-inf'), float('inf'), max(left.maxSize,
            right.maxSize))
        )

    def largestBST(self, root):
        # Initialize the recursive process and return the size of the largest
        # BST subtree.
        return self.largestBSTSubtreeHelper(root).maxSize

# TC: O(N).
# SC: O(N).
