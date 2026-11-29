"""
Print root to leaf path in BT

Given the root of a binary tree. Return all the root-to-leaf paths in the binary
tree.

A leaf node of a binary tree is the node which does not have a left and right
child.

Example 1:
    Input: root = [1, 2, 3, null, 5, null, 4]
    Diagram:
               1
         ┌─────┴──┐
         2        3
         └──┐     └──┐
            5        4
    Output: [ [1, 2, 5] , [1, 3, 4] ]
    Explanation: There are only two paths from root to leaf.
        From root 1 to 5 , 1 -> 2 -> 5.
        From root 1 to 4 , 1 -> 3 -> 4.

Example 2:
    Input: root = [1, 2, 3, 4, 5]
    Diagram:
                  1
            ┌─────┴──┐
            2        3
         ┌──┴──┐
         4     5
    Output: [ [1, 2, 4] , [1, 2, 5] , [1, 3] ]
    Explanation:

Constraints:
    1 <= Number of Nodes <= 3*10^3
    -10^3 <= Node.val <= 10^3

Worked example:
    1. With root 4 and children 2 and 6, save [4, 2] at the left leaf.
    2. Backtrack to 4, then save [4, 6] at the right leaf.

Source:
https://takeuforward.org/practice/dsa/print-root-to-leaf-path-in-bt
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Use DFS backtracking with a shared current path.
# Pattern: Save a path at a leaf and undo each choice when returning.


class Solution:
    """
    Steps:
    - Initialize an empty vector allPaths to store all root-to-leaf paths.
    - Use a helper function for DFS traversal that keeps a temporary vector
      currentPath.
    - At each node, add its value to currentPath.

    Related: Right/Left View of BT.
    """

    def allRootToLeaf(self, root):
        # Initialize an empty list to store all paths
        all_paths = []

        # Helper function to perform DFS and find all paths
        def dfs(node, path):
            if not node:
                return

            # Append the current node's data to the path
            path.append(node.data)

            # If it's a leaf node, append the path to all_paths
            if not node.left and not node.right:
                all_paths.append(list(path))
            else:
                # Recursively call the function on the left and right children
                dfs(node.left, path)
                dfs(node.right, path)

            # Backtrack by removing the current node from the path
            path.pop()

        # Call the helper function with the root node and an empty path
        dfs(root, [])

        return all_paths

# TC: O(N).
# SC: O(N).
