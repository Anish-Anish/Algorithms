"""
Count total nodes in a complete BT

Return the number of nodes in a binary tree given its root.

Every level in a complete binary tree possibly with the exception of the final
one is fully filled, and every node in the final level is as far to the left as
it can be. At the last level h, it can have 1 to 2^h nodes inclusive.

Example 1:
    Input: root = [1, 2, 3, 4, 5, 6]
    Diagram:
                  1
            ┌─────┴─────┐
            2           3
         ┌──┴──┐     ┌──┘
         4     5     6
    Output: 6
    Explanation:

Example 2:
    Input: root = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    Diagram:
                        1
                  ┌─────┴─────┐
                  2           3
            ┌─────┴──┐     ┌──┴──┐
            4        5     6     7
         ┌──┴──┐
         8     9
    Output: 9
    Explanation:

Constraints:
    1 <= Number of Node <= 5*10^4
    -10^5 <= Node.val <= 10^5
    The tree is guaranteed to be complete.

Worked example:
    1. In the complete tree [4, 2, 6, 1, 3, 5], the left subtree has three nodes
       and the right has two.
    2. Including root 4 gives six nodes.

Source:
https://takeuforward.org/practice/dsa/count-total-nodes-in-a-complete-bt
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeOptimal1 (object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Brute:
# Approach: Compare extreme heights to count perfect subtrees.
# Pattern: A perfect subtree count follows directly from its height.


class SolutionBrute:
    """
    Steps:
    - Start by setting up a variable to keep track of the total number of nodes
      in the tree, initializing it to 0.
    - **Define a Recursive Inorder Traversal Function:**.
    - **Base Case:** If the current node is null, return immediately as this
      signifies that there are no more nodes to process in this path.

    Related: Minimum time taken to burn the BT from a given Node.
    """

    # Function to perform inorder
    # traversal and count nodes
    def inorder(self, root, count):
        # Base case: If the current
        # node is NULL, return
        if root is None:
            return

        # Increment count
        # for the current node
        count[0] += 1

        # Recursively call inorder
        # on the left subtree
        self.inorder(root.left, count)

        # Recursively call inorder
        # on the right subtree
        self.inorder(root.right, count)

    # Function to count nodes in the binary tree
    def count_nodes(self, root):
        # Base case: If the root is NULL,
        # the tree is empty, return 0
        if root is None:
            return 0

        # Initialize count variable to
        # store the number of nodes
        count = [0]

        # Call the inorder traversal
        # function to count nodes
        self.inorder(root, count)

        # Return the final count of
        # nodes in the binary tree
        return count[0]

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Compare extreme heights to count perfect subtrees.
# Pattern: A perfect subtree count follows directly from its height.


class Solution:
    """
    Steps:
    - Base Case: If the current node is null, return 0, indicating there are no
      nodes to count at this point.
    - Recursive Calls: Compute the heights of the left and right subtrees by
      making recursive calls.

    Related: Minimum time taken to burn the BT from a given Node.
    """

    # Function to count nodes
    # in a binary tree
    def count_nodes(self, root):
        # Base case: If the root
        # is NULL, there are no nodes
        if root is None:
            return 0

        # Find the left height and
        # right height of the tree
        lh = self.find_height_left(root)
        rh = self.find_height_right(root)

        # Check if the last level
        # is completely filled
        if lh == rh:
            # If so, use the formula for
            # total nodes in a perfect
            # binary tree i.e. 2^h - 1
            return (1 << lh) - 1

        # If the last level is not completely
        # filled, recursively count nodes in
        # left and right subtrees
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)

    # Function to find the left height of a tree
    def find_height_left(self, node):
        height = 0
        # Traverse left child until
        # reaching the leftmost leaf
        while node:
            height += 1
            node = node.left
        return height

    # Function to find the right height of a tree
    def find_height_right(self, node):
        height = 0
        # Traverse right child until
        # reaching the rightmost leaf
        while node:
            height += 1
            node = node.right
        return height

# TC: O(log N * log N).
# SC: O(log N).
