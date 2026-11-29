"""
Zig Zag or Spiral Traversal

Given the root of a binary tree, return the zigzag level order traversal of its
nodes' values. (i.e., from left to right, then right to left for the next level
and alternate between).

Example 1:
    Input: root = [1, 2, 3, null, 4, 8, 5]
    Diagram:
               1
         ┌─────┴─────┐
         2           3
         └──┐     ┌──┴──┐
            4     8     5
    Output: [ [1] , [3, 2], [4, 8, 5] ]
    Explanation: So at root we move from left to right.
        At next level we move in opposite direction i.e. from right to left.
        At next level again reverse the traversal i.e. from left to right.

Example 2:
    Input: root = [3, 9, 20, null, null, 15, 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: [ [3] , [20, 9], [15, 7] ]
    Explanation: So at root we move from left to right.
        At next level we move in opposite direction i.e. from right to left ,
        from 20 to 9.
        At next level again reverse the traversal i.e. from left to right, from
        15 to 7.

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. With root 4 and children 2 and 6, the first level yields [4].
    2. Reverse the next level's order to yield [6, 2].

Source:
https://takeuforward.org/practice/dsa/zig-zag-or-spiral-traversal
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Traverse levels with alternating output direction.
# Pattern: BFS finds the levels, and a flag sets each level's order.


class Solution:
    """
    Steps:
    - Enqueue the root node of the binary tree into the queue to start the
      traversal.
    - Proceed with the following steps while the queue is not empty.
    - Determine the current size of the queue, which reflects the number of
      nodes present at the current level of the tree.

    Related: Boundary Traversal.
    """

    def zigzagLevelOrder(self, root):
        # List to store the result of zigzag traversal
        result = []

        # Check if the root is NULL, return an empty result
        if not root:
            return result

        # Queue to perform level order traversal
        nodesQueue = deque([root])

        # Flag to determine the direction of traversal (left to right or right
        # to left)
        leftToRight = True

        # Continue traversal until the queue is empty
        while nodesQueue:
            # Get the number of nodes at the current level
            size = len(nodesQueue)

            # List to store the values of nodes at the current level
            row = [0] * size

            # Traverse nodes at the current level
            for i in range(size):
                # Get the front node from the queue
                node = nodesQueue.popleft()

                # Determine the index to insert the node's value based on the
                # traversal direction
                index = i if leftToRight else (size - 1 - i)

                # Insert the node's value at the determined index
                row[index] = node.val

                # Enqueue the left and right children if they exist
                if node.left:
                    nodesQueue.append(node.left)
                if node.right:
                    nodesQueue.append(node.right)

            # Switch the traversal direction for the next level
            leftToRight = not leftToRight

            # Add the current level's values to the result list
            result.append(row)

        # Return the final result of zigzag level order traversal
        return result

# TC: O(N).
# SC: O(N).
