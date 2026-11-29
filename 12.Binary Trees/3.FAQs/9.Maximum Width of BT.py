"""
Maximum Width of BT

Given the root of a binary tree, return the maximum width of the given tree.

The width of a level is the number of positions between its leftmost and
rightmost non-null nodes, inclusive.

When calculating this width, include any null positions between these two nodes
as though the tree were laid out like a complete binary tree. Null positions
outside the leftmost and rightmost non-null nodes are not counted.

The maximum width is the largest width among all levels.

Example 1:
    Input: root = [1, 3, 2, 5, 3, null, 9]
    Diagram:
                  1
            ┌─────┴──┐
            3        2
         ┌──┴──┐     └──┐
         5     3        9
    Output: 4
    Explanation:
        So if the below tree would be a complete binary tree then there would be
        total 4 nodes in the last level.
        So the maximum width of the binary tree is between the nodes with value
        5 and 9 is equal to 4.

Example 2:
    Input: root = [1, 3, 2, 5, null, null, 9, 6, null, 7]
    Diagram:
                  1
               ┌──┴──┐
               3     2
            ┌──┘     └─────┐
            5              9
         ┌──┘           ┌──┘
         6              7
    Output: 7
    Explanation:
        If the below tree would be a complete binary tree then at last levels
        there would b 7 nodes including the node with value 6 and 7.
        So the maximum width of binary tree is 7.

Constraints:
    1 <= Number of Nodes <= 3000
    -1000 <= Node.val <= 1000

Worked example:
    1. For level-order tree [1, 3, 2, 5, null, null, 9], the last level has 5
       and 9 at opposite ends.
    2. Including the two gaps, its width is 4.

Source:
https://takeuforward.org/practice/dsa/maximum-width-of-bt
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Use positions from a conceptual complete tree.
# Pattern: Position differences count missing nodes between the endpoints.


class Solution:
    """
    Steps:
    - Begin by initializing a variable ans to keep track of the maximum width
      encountered. If the root node is null, return 0 as the width of an empty
      tree is zero.
    - Set up a queue for level-order traversal, where each queue element is a
      Pair consisting of a node and its index within the level. Start by
      enqueuing the root node along with its initial index of 0.
    - While the queue contains elements, process each level as follows.

    Related: Lowest Common Ancestor in BT.
    """

    # Function widthOfBinaryTree to find the
    # maximum width of the Binary Tree
    def widthOfBinaryTree(self, root):
        # If the root is null,
        # the width is zero
        if not root:
            return 0

        # Initialize a variable 'ans'
        # to store the maximum width
        ans = 0

        # Create a queue to perform level-order
        # traversal, where each element is a pair
        # of TreeNode* and its position in the level
        q = deque([(root, 0)])

        # Perform level-order traversal
        while q:
            # Get the number of
            # nodes at the current level
            size = len(q)
            # Get the position of the front
            # node in the current level
            mmin = q[0][1]

            # Store the first and last positions
            # of nodes in the current level
            first = last = 0

            # Process each node
            # in the current level
            for i in range(size):
                # Calculate current position relative
                # to the minimum position in the level
                cur_id = q[0][1] - mmin
                # Get the current node
                node = q[0][0]
                # Pop the front node from the queue
                q.popleft()

                # If this is the first node in the level,
                # update the 'first' variable
                if i == 0:
                    first = cur_id

                # If this is the last node in the level,
                # update the 'last' variable
                if i == size - 1:
                    last = cur_id

                # Enqueue the left child of the
                # current node with its position
                if node.left:
                    q.append((node.left, cur_id * 2 + 1))

                # Enqueue the right child of the
                # current node with its position
                if node.right:
                    q.append((node.right, cur_id * 2 + 2))

            # Update the maximum width by calculating
            # the difference between the first and last
            # positions, and adding 1
            ans = max(ans, last - first + 1)

        # Return the maximum
        # width of the binary tree
        return ans

# TC: O(N).
# SC: O(N).
