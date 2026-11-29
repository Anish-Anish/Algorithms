"""
Vertical Order Traversal

Compute the binary tree's vertical order traversal given its root.

The left and right children of a node at location (row, col) will be at (row +
1, col - 1) and (row + 1, col + 1), respectively. The tree's root is located at
(0, 0).

The vertical order traversal of a binary tree is a list of top-to-bottom
orderings for each column index starting from the leftmost column and ending on
the rightmost column. There may be multiple nodes in the same row and same
column. In such a case, sort these nodes by their values. Return the binary
tree's vertical order traversal.

Example 1:
    Input: root = [3, 9, 20, null, null, 15, 7]
    Diagram:
              3
          ┌───┴───────┐
          9          20
                  ┌───┴───┐
                 15       7
    Output: [ [9] , [3, 15] , [20] , [7] ]
    Explanation:
        Column -1: Only node 9 is in this column.
        Column 0: Nodes 3 and 15 are in this column in that order from top to
        bottom.
        Column 1: Only node 20 is in this column.
        Column 2: Only node 7 is in this column.

Example 2:
    Input: root = [1, 2, 3, 4, 5, 6, 7]
    Diagram:
                  1
            ┌─────┴─────┐
            2           3
         ┌──┴──┐     ┌──┴──┐
         4     5     6     7
    Output: [ [4] , [2] , [1, 5, 6] , [3] , [7] ]
    Explanation:
        Column -2: Only node 4 is in this column.
        Column -1: Only node 2 is in this column.
        Column 0: Nodes 1, 5, and 6 are in this column.1 is at the top, so it
        comes first. 5 and 6 are at the same position (2, 0), so we sort them by
        their value, 5 before 6.
        Column 1: Only node 3 is in this column.
        Column 2: Only node 7 is in this column.

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. Root 4 has children 2 and 6. The middle grandchildren are 3 and 5.
    2. Group from left to right to get [[2], [4, 3, 5], [6]].

Source:
https://takeuforward.org/practice/dsa/vertical-order-traversal
"""

from collections import defaultdict, deque

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Group nodes by column and respect row and value ties.
# Pattern: Coordinates turn a tree view into a grouping and ordering problem.


class Solution:
    """
    Steps:
    - Set up a queue for performing a breadth-first search (BFS) traversal of
      the tree, starting with the root node positioned at coordinates (0, 0),
      where '0' represents the root's vertical column and level.
    - Finally, compile these column vectors into a 2D vector that represents the
      vertical order traversal of the binary tree, ensuring that nodes are
      ordered by their vertical column positions.

    Related: Boundary Traversal.
    """

    def verticalTraversal(self, root):
        # Perform vertical order traversal of a binary tree.
        # :param root: TreeNode - The root of the binary tree.
        # :return: List[List[int]] - A list of lists containing the vertical
        # order traversal.

        if not root:
            return []

        # Dictionary to store the nodes at each vertical distance and level.
        # nodes_map[x][y] will hold a list of nodes at vertical distance x and
        # level y.
        nodes_map = defaultdict(lambda: defaultdict(list))

        # Queue for BFS traversal (stores node along with its x and y
        # coordinates)
        queue = deque([(root, 0, 0)])  # (node, x, y)

        # Perform BFS to populate nodes_map with nodes at each (x, y)
        # coordinate.
        while queue:
            node, x, y = queue.popleft()

            # Add the node's value to the map at the correct x and y
            nodes_map[x][y].append(node.data)

            # Add the left child with updated coordinates to the queue
            if node.left:
                queue.append((node.left, x - 1, y + 1))

            # Add the right child with updated coordinates to the queue
            if node.right:
                queue.append((node.right, x + 1, y + 1))

        # Prepare the result by sorting keys and compiling nodes
        result = []
        for x in sorted(nodes_map):
            column = []
            for y in sorted(nodes_map[x]):
                # Sort the nodes at the same position to maintain the order
                column.extend(sorted(nodes_map[x][y]))
            result.append(column)

        return result

# TC: O(N * log2N * log2N * log2N).
# SC: O(N + N/2).
