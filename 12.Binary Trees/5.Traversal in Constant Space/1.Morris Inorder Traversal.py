"""
Morris Inorder Traversal

Given root of binary tree, return the Inorder traversal of the binary tree.

Morris Inorder Traversal is a tree traversal algorithm aiming to achieve a space
complexity of O(1) without recursion or an external data structure.

Example 1:
    Input: root = [1, 4, null, 4, 2]
    Diagram:
                  1
            ┌─────┘
            4
         ┌──┴──┐
         4     2
    Output: [4, 4, 2, 1]
    Explanation:

Example 2:
    Input: root = [1, null, 2, 3]
    Diagram:
         1
         └─────┐
               2
            ┌──┘
            3
    Output: [1, 3, 2]
    Explanation:

Constraints:
    1 <= Number of Nodes <= 100
    -100 <= Node.val <= 100

Worked example:
    1. For root 4 with children 2 and 6, thread 2 back to 4.
    2. Visit 2, remove the thread and visit 4, then visit 6. The order is [2, 4,
       6].

Source:
https://takeuforward.org/practice/dsa/morris-inorder-traversal-
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Use temporary inorder predecessor threads.
# Pattern: A temporary link returns from the left subtree without a stack.


class Solution:
    """
    Steps:
    - Begin by initializing the current node to the root of the binary tree.
    - While the current node is not null.
    - If the current node lacks a left child, print its value and move to the
      right child by setting the current node to its right child.

    Related: Morris Preorder Traversal.
    """

    def getInorder(self, root):
        # List to store inorder traversal
        inorder = []
        # Pointer to current node
        cur = root

        while cur is not None:
            if cur.left is None:
                # Add current node's value and move to right child
                inorder.append(cur.data)
                cur = cur.right
            else:
                # Find predecessor
                prev = cur.left
                while prev.right and prev.right != cur:
                    prev = prev.right

                if prev.right is None:
                    # Establish temporary link
                    prev.right = cur
                    # Move to left child
                    cur = cur.left
                else:
                    # Remove temporary link
                    # Add current node's value
                    # Move to right child
                    prev.right = None
                    inorder.append(cur.data)
                    cur = cur.right

        # Return inorder traversal
        return inorder

# TC: O(2N).
# SC: O(1).
