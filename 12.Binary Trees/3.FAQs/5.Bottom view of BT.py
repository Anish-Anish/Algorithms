"""
Bottom view of BT

Given root of binary tree, return the bottom view of the binary tree.

The bottom view of a binary tree is the set of nodes visible when the tree is
viewed from the bottom. Return nodes from the leftmost node to the rightmost
node. Also if 2 nodes are outside the shadow of the tree and are at the same
position then consider the node that appears later in level traversal.

Example 1:
    Input: root = [20, 8, 22, 5, 3, null, 25, null, null, 10 ,14]
    Diagram:
                             20
              ┌───────────────┴───┐
              8                  22
          ┌───┴───────┐           └───┐
          5           3              25
                  ┌───┴───┐
                 10      14
    Output: [5, 10, 3, 14, 25]
    Explanation: From left to right the path is as follows :
        First we encounter node with value 5.
        Then we have nodes 8 , 10 but from bottom only 10 will be visible.
        Next we have 20 , 3 but from bottom only 3 will be visible.
        Next we have 14 , 22 but from bottom only 14 will be visible.
        Then we encounter node with value 25.

Example 2:
    Input: root = [20, 8, 22, 5, 3, 4, 25, null, null, 10 ,14]
    Diagram:
                             20
              ┌───────────────┴───────┐
              8                      22
          ┌───┴───────┐           ┌───┴───┐
          5           3           4      25
                  ┌───┴───┐
                 10      14
    Output: [5, 10, 4, 14, 25]
    Explanation: From left to right the path is as follows :
        First we encounter node with value 5.
        Then we have nodes 8 , 10 but from bottom only 10 will be visible.
        Next we have 20 , 3 and 4. The 3 and 4 will be nodes visible from bottom
        but as the node 4 appears later from left to right , so only node 4 will
        be considered visible.
        Next we have 14 , 22 but from bottom only 14 will be visible.
        Then we encounter node with value 25.

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. Root 4 has children 2 and 6. Put leaf 5 under 6 in the middle column.
    2. Looking from below shows 5 in place of 4, giving [2, 5, 6].

Source:
https://takeuforward.org/practice/dsa/bottom-view-of-bt
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Keep the last level-order node in each column.
# Pattern: A deeper node replaces any shallower one in its vertical column.


class Solution:
    """
    Steps:
    - Begin by initializing an empty vector to hold the final result of the
      bottom view.
    - If the tree is empty (i.e., the root is null), immediately return the
      empty result vector.
    - Set up a queue to facilitate BFS traversal. Each entry in the queue will
      be a pair consisting of a node and its corresponding horizontal distance.

    Related: Top View of BT.
    """

    def bottomView(self, root):
        # List to store the result
        ans = []

        # Check if the tree is empty
        if not root:
            return ans

        # Dictionary to store the bottom view nodes
        # based on their vertical positions
        mpp = {}

        # Queue for BFS traversal, each
        # element is a pair containing node
        # and its vertical position
        q = deque([(root, 0)])

        # BFS traversal
        while q:
            # Retrieve the node and its vertical
            # position from the front of the queue
            node, line = q.popleft()

            # Update the dictionary with the node's data
            # for the current vertical position
            mpp[line] = node.data

            # Process left child
            if node.left:
                # Push the left child with a decreased
                # vertical position into the queue
                q.append((node.left, line - 1))

            # Process right child
            if node.right:
                # Push the right child with an increased
                # vertical position into the queue
                q.append((node.right, line + 1))

        # Transfer values from the
        # dictionary to the result list
        for key in sorted(mpp.keys()):
            ans.append(mpp[key])

        return ans

# TC: O(N*logN).
# SC: O(N).
