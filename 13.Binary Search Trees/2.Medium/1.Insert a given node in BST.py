"""
Insert a given node in BST

Given the root node of a binary search tree (BST) and a value val to insert into
the tree. Return the root node of the BST after the insertion.

It is guaranteed that the new value does not exist in the original BST. Note
that the compiler output shows true if the node is added correctly, else false.

Example 1:
    Input: root = [4, 2, 7, 1, 3] , val = 5
    Diagram:
                  4
            ┌─────┴──┐
            2        7
         ┌──┴──┐
         1     3
    Output: [4, 2, 7, 1, 3, 5]
    Explanation:
        Below is image where the node 5 is inserted
        There is another way to insert the given val as shown below.

Example 2:
    Input: root = [40, 20, 60, 10, 30, 50, 70] , val = 25
    Diagram:
                     40
              ┌───────┴───────┐
             20              60
          ┌───┴───┐       ┌───┴───┐
         10      30      50      70
    Output: [40, 20, 60, 10, 30, 50, 70, null, null, 25]
    Explanation:
        Below is image where the node 25 is inserted

Constraints:
    1 <= Number of nodes <= 10^4
    -10^8 <= Node.val <= 10^8
    All values in tree are unique.
    -10^8 <= val <= 10^8
    It is guaranteed that the val does not exists in original BST.

Worked example:
    1. Insert 5 into root 4 with right child 6.
    2. Go right at 4, then left at 6. Attach 5 there.

Source:
https://takeuforward.org/practice/dsa/insert-a-given-node-in-bst
"""

class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

# =====================================================
# Solution:
# Approach: Follow BST comparisons and attach at an empty link.
# Pattern: Insertion uses the same route as an unsuccessful search.


class Solution:
    """
    Steps:
    - Initiate a traversal of the tree to locate the correct insertion point by
      comparing the value to be inserted with the value of the current node.
    - If the value to be inserted is less than the value of the current node,
      proceed to explore the left subtree.
    - If the value to be inserted is greater than the value of the current node,
      proceed to explore the right subtree.

    Related: Delete a node in BST.
    """

    # Recursive function to insert a value into the BST
    def solve(self, node, val):
        # If the current node is None, create a new TreeNode with the given
        # value
        if node is None:
            return TreeNode(val)

        # Traverse the tree to find the correct insertion point
        if val < node.data:
            # Move to the left subtree
            node.left = self.solve(node.left, val)
        elif val > node.data:
            # Move to the right subtree
            node.right = self.solve(node.right, val)

        # Return the (potentially modified) node
        return node

    # Public method to start the insertion process
    def insertIntoBST(self, root, val):
        return self.solve(root, val)

# TC: O(H).
# SC: O(1).
