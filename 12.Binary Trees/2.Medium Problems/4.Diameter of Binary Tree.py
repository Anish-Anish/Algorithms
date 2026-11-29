"""
Diameter of Binary Tree

Given the root of a binary tree, return the length of the diameter of the tree.

The diameter of a binary tree is the length of the longest path between any two
nodes in the tree. It may or may not pass through the root.

Example 1:
    Input: root = [1, 2, 3, 4, 5]
    Diagram:
                  1
            ┌─────┴──┐
            2        3
         ┌──┴──┐
         4     5
    Output: 3
    Explanation: The path length between node 4 and 3 is of length 3.
        There are other ways to reach the solution.

Example 2:
    Input: root = [1, 2, 3, null, 4, null, 5]
    Diagram:
               1
         ┌─────┴──┐
         2        3
         └──┐     └──┐
            4        5
    Output: 4
    Explanation: The path length between node 4 and 5 is of length 4.

Constraints:
    1 <= Number of Nodes <= 10^4
    -100 <= Node.val <= 100

Worked example:
    1. With root 4, children 2 and 6, and 2's left child 1, the longest path is
       1 -> 2 -> 4 -> 6.
    2. That path uses three edges.

Source:
https://takeuforward.org/practice/dsa/diameter-of-binary-tree
"""

from typing import List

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
# Approach: Combine two child heights to find the widest path.
# Pattern: Each path can be scored at its highest node.


class SolutionBrute:
    """
    Steps:
    - Start by initializing a global variable diameter to keep track of the
      maximum diameter encountered during the traversal. This variable will be
      updated at each node as the tree is traversed.

    Related: Check for balanced binary tree.
    """

    # Function to compute the height of a subtree
    def height(self, node):
        if node is None:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))

    # Function to find the diameter of a binary tree (Brute Force)
    def diameterOfBinaryTree(self, root):
        if root is None:
            return 0

        # Get the height of left and right subtrees
        leftHeight = self.height(root.left)
        rightHeight = self.height(root.right)

        # Calculate diameter through the current node
        currentDiameter = leftHeight + rightHeight

        # Recursively calculate the diameter of left and right subtrees
        leftDiameter = self.diameterOfBinaryTree(root.left)
        rightDiameter = self.diameterOfBinaryTree(root.right)

        # Return the maximum of the three values
        return max(currentDiameter, max(leftDiameter, rightDiameter))

# TC: O(N^2).
# SC: O(H).

# =====================================================
# Optimal:
# Approach: Combine two child heights to find the widest path.
# Pattern: Each path can be scored at its highest node.


class Solution:
    """
    Steps:
    - Start by initializing a variable diameter to keep track of the maximum
      diameter of the tree. Then, create a helper function named height that
      accepts a node and a reference to the diameter variable.
    - Once the entire tree has been traversed, return the maximum diameter
      recorded during the traversal as the final result.

    Related: Check for balanced binary tree.
    """

    # Function to find the diameter of a binary tree
    def diameterOfBinaryTree(self, root: TreeNodeOptimal1) -> int:
        # Initialize the variable to store the diameter of the tree
        diameter = [0]

        # Call the height function to traverse the tree and calculate diameter
        self.height(root, diameter)

        # Return the calculated diameter
        return diameter[0]

    # Function to calculate the height of the tree and update the diameter
    def height(self, node: TreeNodeOptimal1, diameter: List[int]) -> int:
        # Base case: If the node is None, return 0 indicating an empty tree
        # height
        if not node:
            return 0

        # Recursively calculate the height of left and right subtrees
        lh = self.height(node.left, diameter)
        rh = self.height(node.right, diameter)

        # Update the diameter with the maximum of current diameter
        diameter[0] = max(diameter[0], lh + rh)

        # Return the height of the current node's subtree
        return 1 + max(lh, rh)

# TC: O(N).
# SC: O(H).
