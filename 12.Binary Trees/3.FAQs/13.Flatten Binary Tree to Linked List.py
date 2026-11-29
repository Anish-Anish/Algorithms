"""
Flatten Binary Tree to Linked List

You are given the root of a binary tree.

Re-arrange the tree in place so that it becomes a singly linked list in-order of
a preorder traversal:

Each node’s right pointer must point to the next node in preorder.

Each node’s left pointer must be set to null.

The relative order of nodes must be exactly the preorder sequence of the
original tree.

The transformation must be done on the original tree structure; do not create
any new nodes.

Example 1:
    Input: root = [1,2,5,3,4,null,6]
    Output: [1,null,2,null,3,null,4,null,5,null,6]
    Explanation:
        Preorder of original tree: 1-2-3-4-5-6 → the same order appears in the
        list.

Example 2:
    Input: root = []
    Output: []
    Explanation: An empty tree stays empty.

Constraints:
    0 <= number of nodes <= 2000
    -100 <= Node.val <= 100

Worked example:
    1. If 4 has children 2 and 6 and node 2 has child 1, visit 4, 2, 1, 6.
    2. Clear left links and connect those nodes along right links.

Source:
https://takeuforward.org/practice/dsa/flatten-binary-tree-to-linked-list
"""

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

# =====================================================
# Solution:
# Approach: Rewire the tree into a preorder right chain.
# Pattern: The flattened order is root, then left subtree, then right subtree.


class Solution:
    """
    Steps:
    - Use recursion or iteration to traverse the tree in preorder (root → left →
      right).
    - Maintain a pointer prev to the previously processed node in the preorder
      sequence.
    - Set prev.right = current node to link the previous node to the current
      node.

    Related: Count total nodes in a complete BT.
    """

    def __init__(self):
        # Pointer to keep track of previous node in preorder
        self.prev = None

    # Helper recursive function to flatten the tree
    def flattenHelper(self, root):
        if not root:
            return

        # Recursively flatten right subtree first
        self.flattenHelper(root.right)

        # Recursively flatten left subtree
        self.flattenHelper(root.left)

        # Rearrange pointers
        root.right = self.prev
        root.left = None
        self.prev = root

    # Public function to flatten the tree
    def flatten(self, root):
        self.prev = None
        self.flattenHelper(root)

# TC: O(n).
# SC: O(h).
