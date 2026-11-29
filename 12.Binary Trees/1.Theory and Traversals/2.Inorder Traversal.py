"""
Inorder Traversal

Given root of binary tree, return the Inorder traversal of the binary tree.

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
    -100 Node.val <= 100

Worked example:
    1. Start at root 4 with children 2 and 6.
    2. Visit the left leaf, then 4, then the right leaf. The order is [2, 4, 6].

Source:
https://takeuforward.org/practice/dsa/inorder-traversal
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeIterativeApproach1:
    def __init__(self, x):
        self.data = x
        self.left = None
        self.right = None

# =====================================================
# Recursive Approach:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursiveApproach:
    """
    Steps:
    - To perform the inorder traversal, we follow these steps.
    - First, we check if the current node is null. If it is, we return because
      there is nothing to process.
    - If the current node is not null, we move to the left child of the current
      node and repeat the process.

    Related: Preorder Traversal.
    """

    def __init__(self):
        pass

    def recursiveInorder(self, root, arr):
        # If the current Tree is NULL (base case for recursion), return
        if root is None:
            return
        # Recursively traverse the left subtree
        self.recursiveInorder(root.left, arr)
        # Push the current TreeNode's value into the vector
        arr.append(root.data)
        # Recursively traverse the right subtree
        self.recursiveInorder(root.right, arr)

    # Function to initiate inorder traversal and return the resulting vector
    def inorder(self, root):
        # Create an empty vector to store inorder traversal values
        arr = []
        # Call the inorder traversal function
        self.recursiveInorder(root, arr)
        # Return the resulting vector containing inorder traversal values
        return arr

# TC: O(N).

# =====================================================
# Iterative Approach:
# Approach: Iterative traversal with explicit state.
# Pattern: An explicit stack or queue tracks pending states.


class Solution:
    """
    Steps:
    - Iterative traversal with explicit state.
    - An explicit stack or queue tracks pending states.

    Related: Preorder Traversal.
    """

    # Function to perform inorder traversal
    # of a binary tree iteratively
    def inorder(self, root):
        # Initialize a stack to track nodes
        st = []
        # Start from the root node
        node = root
        # Initialize a list to store
        # inorder traversal result
        inorder = []

        # Start an infinite
        # loop for traversal
        while True:
            # If the current node is not NULL
            if node is not None:
                # Push the current
                # node to the stack
                st.append(node)
                # Move to the left child
                # of the current node
                node = node.left
            else:
                # If the stack is empty,
                # break the loop
                if not st:
                    break
                # Retrieve a node from the stack
                node = st.pop()
                # Add the node's value to
                # the inorder traversal list
                inorder.append(node.data)
                # Move to the right child
                # of the current node
                node = node.right

        # Return the inorder
        # traversal result
        return inorder

# TC: O(N).
