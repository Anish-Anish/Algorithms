"""
Preorder Traversal

Given root of binary tree, return the preorder traversal of the binary tree.

Example 1:
    Input: root = [1, 4, null, 4, 2]
    Diagram:
                  1
            ┌─────┘
            4
         ┌──┴──┐
         4     2
    Output: [1, 4, 4, 2]
    Explanation:

Example 2:
    Input: root = [1]
    Output: [1]
    Explanation: Only root node is present.

Constraints:
    1 <= Number of Nodes <= 100
    -100 <= Node.val <= 100

Worked example:
    1. For root 4 with children 2 and 6, record 4 immediately.
    2. Visit left before right. The order is [4, 2, 6].

Source:
https://takeuforward.org/practice/dsa/preorder-traversal
"""

from typing import List

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class TreeNodeIterative1:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

# =====================================================
# Recursive:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursive:
    """
    Steps:
    - Base Case: If the current node is null, it means we have reached the end
      of a subtree and there are no further nodes to explore. Hence the
      recursive function stops and we return from that particular recursive
      call.
    - Process Current Node: The recursive function begins by processing i.e.,
      adding to the array or printing the current node.
    - Traverse Left Subtree: Recursively traverse the left subtree by invoking
      the preorder function on the left child of the current node. This step
      continues the exploration of nodes in a depth-first manner.

    Related: Inorder Traversal.
    """

    def func(self, node, ans):
        if node is None:
            return

        ans.append(node.data)
        self.func(node.left, ans)
        self.func(node.right, ans)

    def preorder(self, root):
        ans = []
        self.func(root, ans)
        return ans

# TC: O(N).
# SC: O(N).

# =====================================================
# Iterative:
# Approach: Iterative traversal with explicit state.
# Pattern: An explicit stack or queue tracks pending states.


class Solution:
    """
    Steps:
    - Iterative traversal with explicit state.
    - An explicit stack or queue tracks pending states.

    Related: Inorder Traversal.
    """

    # Function to perform preorder traversal
    # of a binary tree iteratively
    def preorder(self, root: TreeNodeIterative1) -> List[int]:
        # Initialize list to store
        # the preorder traversal result
        preorder = []

        # If the root is None, return
        # an empty traversal result
        if root is None:
            return preorder

        # Create a stack to store
        # nodes during traversal
        st = []
        # Push the root node
        # onto the stack
        st.append(root)

        # Perform iterative preorder traversal
        while st:
            # Get the current node
            # from the top of the stack
            root = st.pop()

            # Add the node's value to
            # the preorder traversal result
            preorder.append(root.val)

            # Push the right child
            # onto the stack if exists
            if root.right:
                st.append(root.right)

            # Push the left child onto
            # the stack if exists
            if root.left:
                st.append(root.left)

        # Return the preorder
        # traversal result
        return preorder

# TC: O(N).
# SC: O(H).
