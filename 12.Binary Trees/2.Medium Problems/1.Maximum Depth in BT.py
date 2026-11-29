"""
Maximum Depth in BT

Given root of the binary tree, return its maximum depth.

A binary tree's maximum depth is number of nodes along the longest path from
root node down to the farthest node.

Example 1:
    Input: root = [1, 2, 3, null, null, null , 6]
    Diagram:
            1
         ┌──┴──┐
         2     3
               └──┐
                  6
    Output: 3
    Explanation: The path from root node 1 to node with value 6 has maximum
        depth with 3 nodes along path.

Example 2:
    Input: root = [3, 9, 20, null, null, 15 , 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: 3
    Explanation: The path from root node 3 to node with value 15 has maximum
        depth with 3 nodes along path.
        There exists other paths to reach the solution.

Constraints:
    1 <= Number of Nodes <= 10^4
    0 <= Node.val <= 10^4

Worked example:
    1. Follow 4 to 2 to 1 on the left. A right child 6 ends earlier.
    2. The longest root-to-leaf path has three nodes, so the depth is 3.

Source:
https://takeuforward.org/practice/dsa/maximum-depth-in-bt
"""

from collections import deque

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

# =====================================================
# Recursive:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursive:
    """
    Steps:
    - If the current node is null (meaning there is no node), return 0. This is
      the base case of our recursion.
    - Recursively find the maximum depth of the left sub-tree and the maximum
      depth of the right sub-tree.
    - The depth of the current node is 1 (for the current node itself) plus the
      maximum of the depths of the left and right sub-trees.

    Related: Check if two trees are identical or not.
    """

    def maxDepth(self, root):
        # Base case: if the node is null, return 0
        if root is None:
            return 0
        # Recursively find the depth of the left and right subtrees
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)
        # The depth of the tree is 1 current node + the maximum depth of the
        # subtrees
        return 1 + max(left, right)

# TC: O(N).
# SC: O(h).

# =====================================================
# Iterative:
# Approach: Iterative traversal with explicit state.
# Pattern: An explicit stack or queue tracks pending states.


class Solution:
    """
    Steps:
    - Iterative traversal with explicit state.
    - An explicit stack or queue tracks pending states.

    Related: Check if two trees are identical or not.
    """

    def maxDepth(self, root):
        # If the tree is empty, return 0
        if root is None:
            return 0

        # Create a queue to hold nodes to be processed
        q = deque([root])
        # Initialize level to 0
        level = 0

        # While there are nodes in the queue
        while q:
            # Get the number of nodes at the current level
            size = len(q)

            # Process all nodes at the current level
            for _ in range(size):
                # Get the front node in the queue
                front = q.popleft()

                # Enqueue left child if it exists
                if front.left is not None:
                    q.append(front.left)

                # Enqueue right child if it exists
                if front.right is not None:
                    q.append(front.right)
            # Increment level to move to the next level
            level += 1

        # Return the maximum depth
        return level

# TC: O(N).
# SC: O(w).
