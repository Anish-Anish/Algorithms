"""
Correct BST with two nodes swapped

Given the root of a binary search tree (BST), where the values of exactly two
nodes of the tree were swapped by mistake.

Recover the tree without changing its structure.

Example 1:
    Input: root = [1, 3, null, null, 2]
    Diagram:
               1
         ┌─────┘
         3
         └──┐
            2
    Output: [3, 1, null, null, 2]
    Explanation:
        3 cannot be a left child of 1 because 3 > 1. Swapping 1 and 3 makes the
        BST valid.

Example 2:
    Input: root = [3, 1, 4, null, null, 2]
    Diagram:
            3
         ┌──┴─────┐
         1        4
               ┌──┘
               2
    Output: [2, 1, 4, null, null, 3]
    Explanation:
        2 cannot be in the right subtree of 3 because 2 < 3. Swapping 2 and 3
        makes the BST valid.

Constraints:
    1 <= Number of Nodes <= 10^4
    -2^31 <= Node.val <= 2^31 - 1

Worked example:
    1. A valid sequence [1, 2, 3] becomes [3, 2, 1] after swapping endpoints.
    2. The out-of-order endpoints are 3 and 1. Swap their values back.

Source:
https://takeuforward.org/practice/dsa/correct-bst-with-two-nodes-swapped
"""

class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class TreeNodeOptimal1:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Brute:
# Approach: Sort and scan candidates.
# Pattern: Sorting can group values or establish priority.


class SolutionBrute:
    """
    Steps:
    - Perform an inorder traversal of the BST to gather the node values into an
      array. Sort this array to get the correct inorder sequence of the BST.
    - Traverse the BST again using inorder traversal, comparing each node's
      value with the corresponding value in the sorted array.
    - When a mismatch is found between a node's value and the value from the
      sorted array, update the BST node with the correct value from the sorted
      array.

    Related: Two sum in BST.
    """

    def __init__(self):
        self.inorderValues = []
        self.index = 0

    def recoverTree(self, root):
        # Step 1: Collect node values via inorder traversal
        self.collectInorder(root)

        # Step 2: Sort the values to get correct inorder sequence
        self.inorderValues.sort()

        # Step 3: Traverse again and assign sorted values back
        self.restoreInorder(root)

    def collectInorder(self, root):
        if not root:
            return
        self.collectInorder(root.left)
        self.inorderValues.append(root.data)
        self.collectInorder(root.right)

    def restoreInorder(self, root):
        if not root:
            return
        self.restoreInorder(root.left)
        root.data = self.inorderValues[self.index]
        self.index += 1
        self.restoreInorder(root.right)

# TC: O(N*logN).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Use inorder inversions to identify the two swapped values.
# Pattern: Only the swapped nodes break the inorder sorting.


class Solution:
    """
    Steps:
    - Perform an inorder traversal of the BST, comparing each node's value with
      the previous node's value (prev) to detect any violations where the
      current node's value is less than the previous node's value. When a
      violation is found.
    - If a second violation occurs, it indicates that the swapped nodes are not
      adjacent, and the last node is identified.
    - If no second violation is found, implying that the swapped nodes are
      adjacent, the middle node identified earlier is retained.

    Related: Two sum in BST.
    """

    def __init__(self):
        # Initialize the pointers
        self.first = None
        self.first_next = None
        self.last = None
        # Previous node initialized to negative infinity
        self.previous_node = TreeNodeOptimal1(float('-inf'))

    def inorderTraversal(self, root: TreeNodeOptimal1):
        if not root:
            return

        # Traverse the left subtree
        self.inorderTraversal(root.left)

        # Identify misplaced nodes
        if self.previous_node and root.data < self.previous_node.data:
            if not self.first:
                self.first = self.previous_node  # First out-of-order node
                # Node next to the first out-of-order node
                self.first_next = root
            else:
                self.last = root  # Second out-of-order node

        # Update previous node to current node
        self.previous_node = root

        # Traverse the right subtree
        self.inorderTraversal(root.right)

    def recoverTree(self, root: TreeNodeOptimal1):
        # Reset the pointers
        self.first = self.first_next = self.last = None
        self.previous_node = TreeNodeOptimal1(float('-inf'))

        # Perform the inorder traversal to find the two nodes
        self.inorderTraversal(root)

        # Correct the BST by swapping the misplaced nodes
        if self.first and self.last:
            # Non-adjacent nodes
            self.first.data, self.last.data = self.last.data, self.first.data
        elif self.first and self.first_next:
            # Adjacent nodes
            self.first.data, self.first_next.data = (
                self.first_next.data, self.first.data
            )

# TC: O(N).
# SC: O(N).
