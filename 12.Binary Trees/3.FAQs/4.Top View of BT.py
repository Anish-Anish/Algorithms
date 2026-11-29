"""
Top View of BT

Given the root of a binary tree, return the top view of the binary tree.

The top view of a binary tree consists of the set of nodes visible when the tree
is observed from above.

Return the values of these nodes ordered from the leftmost to the rightmost
position.

If multiple nodes share the same horizontal distance from the root, only the
node that appears first when traversing from left to right (i.e., the leftmost
node) should be included in the result.

Example 1:
    Input: root = [1, 2, 3, 4, 5, 6, 7]
    Diagram:
                  1
            ┌─────┴─────┐
            2           3
         ┌──┴──┐     ┌──┴──┐
         4     5     6     7
    Output: [4, 2, 1, 3, 7]
    Explanation:

Example 2:
    Input: root = [10, 20, 30, 40, 60, 90, 100]
    Diagram:
                        10
               ┌─────────┴─────────┐
              20                  30
          ┌────┴────┐         ┌────┴────┐
         40        60        90        100
    Output: [40, 20, 10, 30, 100]
    Explanation:

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. Root 4 has children 2 and 6. Put leaf 5 under 6 in the middle column.
    2. Leaf 5 is hidden by 4 from above. The top view is [2, 4, 6].

Source:
https://takeuforward.org/practice/dsa/top-view-of-bt
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Keep the first visible node in each column.
# Pattern: Level order reaches the shallowest node in a column first.


class Solution:
    """
    Steps:
    - Set up a queue to facilitate breadth-first search (BFS) traversal,
      starting with the root node, which is assigned a vertical position of 0.
    - Perform the following steps while the queue is not empty.
    - If the vertical position is already in the map, skip adding this node, as
      a node positioned higher in the tree at this vertical coordinate has
      already been processed and thus represents the top view for that vertical
      line.

    Related: Vertical Order Traversal.
    """

    # Function to return the top view of the binary tree
    def topView(self, root):
        # List to store the result
        ans = []

        # Check if the tree is empty
        if root is None:
            return ans

        # Dictionary to store the top view nodes based on their vertical
        # positions
        mpp = {}

        # Queue for BFS traversal, each element is a pair containing node and
        # its vertical position
        q = deque([(root, 0)])

        # BFS traversal
        while q:
            # Retrieve the node and its vertical position from the front of the
            # queue
            node, line = q.popleft()

            # If the vertical position is not already in the map, add the node's
            # data to the map
            if line not in mpp:
                mpp[line] = node.data

            # Process left child
            if node.left:
                # Push the left child with a decreased vertical position into
                # the queue
                q.append((node.left, line - 1))

            # Process right child
            if node.right:
                # Push the right child with an increased vertical position into
                # the queue
                q.append((node.right, line + 1))

        # Transfer values from the map to the result list
        for key in sorted(mpp.keys()):
            ans.append(mpp[key])

        return ans

# TC: O(N*logN).
# SC: O(N).
