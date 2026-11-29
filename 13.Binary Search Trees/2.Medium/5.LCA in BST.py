"""
LCA in BST

Given the root node of a binary search tree (BST) and two node values p,q.

Return the lowest common ancestors(LCA) of the two nodes in BST.

Example 1:
    Input: root = [5, 3, 6, 2, 4, null, 7] , p = 2, q = 4
    Diagram:
                  5
            ┌─────┴──┐
            3        6
         ┌──┴──┐     └──┐
         2     4        7
    Output: [3]
    Explanation:
        Below is image of the BST

Example 2:
    Input: root = [5, 3, 6, 2, 4, null, 7] , p = 2, q = 7
    Diagram:
                  5
            ┌─────┴──┐
            3        6
         ┌──┴──┐     └──┐
         2     4        7
    Output: [5]
    Explanation:
        Below is image of the BST

Constraints:
    1 <= Number of Nodes <= 10^4
    1 <= Node.val <= 10^5
    All values in BST are unique.
    The values p and q are always present in the given BST.

Worked example:
    1. In a BST with root 4 and children 2 and 6, the targets lie on opposite
       sides.
    2. Their ancestor closest to both is 4.

Source:
https://takeuforward.org/practice/dsa/lca-in-bst
"""

class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

# =====================================================
# Brute:
# Approach: Find the first BST node that divides the target keys.
# Pattern: If both keys lie on one side, the LCA lies there too.


class SolutionBrute:
    """
    Steps:
    - Develop a function that utilizes Depth-First Search (DFS) traversal to
      trace the path from the root of the binary tree to a specified node.
    - Utilize this function to obtain arrays that represent the paths from the
      root node to each of the target nodes.
    - Compare the two arrays by iterating through them to locate the last shared
      element in their respective paths from the root.

    Related: Check if a tree is a BST or not.
    """

    # Finds the path from root to the node containing x.
    def getPath(self, root, path, x):
        # A null node cannot contain the target.
        if root is None:
            return False

        path.append(root)

        # Stop when the target node is found.
        if root.data == x:
            return True

        # Search for the target in either subtree.
        if (
            self.getPath(root.left, path, x) or
            self.getPath(root.right, path, x)
        ):
            return True

        # Backtrack if this path does not contain x.
        path.pop()

        return False

    # Returns the lowest common ancestor of p and q.
    def lca(self, root, p, q):
        path1 = []
        path2 = []

        # Both target nodes must exist in the tree.
        if (
            not self.getPath(root, path1, p) or
            not self.getPath(root, path2, q)
        ):
            return None

        i = 0

        # Find the last common node in both paths.
        while (
            i < len(path1) and
            i < len(path2) and
            path1[i] is path2[i]
        ):
            i += 1

        # Return the actual node from the original tree.
        return path1[i - 1]

# TC: O(N + log(2N)).
# SC: O(log2 N).

# =====================================================
# Optimal:
# Approach: Find the first BST node that divides the target keys.
# Pattern: If both keys lie on one side, the LCA lies there too.


class Solution:
    """
    Steps:
    - Base Case: If root is null, return null (tree is empty).
    - Store the current node's value for easy comparison.
    - Check the position of p and q relative to root.

    Related: Check if a tree is a BST or not.
    """

    # Function to get the LCA in Binary Search Tree
    def lca(self, root, p, q):
        # base case
        if root is None:
            return None

        # Store the current node data
        curr = root.data

        # If both nodes are greater than root
        if curr < p and curr < q:
            # LCA lies in the right subtree
            return self.lca(root.right, p, q)

        # If both nodes are smaller than root
        if curr > p and curr > q:
            # LCA lies in the left subtree
            return self.lca(root.left, p, q)

        # Else root is the LCA
        return root

# TC: O(H).
# SC: O(H).
