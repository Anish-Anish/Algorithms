"""
Postorder Traversal

Given root of binary tree, return the Postorder traversal of the binary tree.

Example 1:
    Input: root = [1, 4, null, 4, 2]
    Diagram:
                  1
            ┌─────┘
            4
         ┌──┴──┐
         4     2
    Output: [4, 2, 4, 1]
    Explanation:

Example 2:
    Input: root = [1, null, 2, 3]
    Diagram:
         1
         └─────┐
               2
            ┌──┘
            3
    Output: [3, 2, 1]
    Explanation:
        \\

Constraints:
    1 <= Number of Nodes <= 100
    -100 <= Node.val <= 100

Worked example:
    1. For root 4 with children 2 and 6, record 2 and 6 first.
    2. Record 4 last to obtain [2, 6, 4].

Source:
https://takeuforward.org/practice/dsa/postorder-traversal
"""

class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

# =====================================================
# Recursive Approach:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursiveApproach:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Preorder Traversal.
    """

    def recursive_postorder(self, root, arr):
        # Base case: if root is None, return
        if root is None:
            return
        # Traverse left subtree
        self.recursive_postorder(root.left, arr)
        # Traverse right subtree
        self.recursive_postorder(root.right, arr)
        # Visit the TreeNode (append TreeNode's data to the array)
        arr.append(root.data)

    def postorder(self, root):
        # Create a list to store the traversal result
        arr = []
        # Perform postorder traversal starting from the root
        self.recursive_postorder(root, arr)
        # Return the postorder traversal result
        return arr

# TC: O(N).
# SC: O(N).

# =====================================================
# Iterative Approach:
# Approach: Iterative traversal with explicit state.
# Pattern: An explicit stack or queue tracks pending states.


class Solution:
    """
    Steps:
    - Push the root node onto the stack to begin traversal.
    - Process nodes in a modified preorder order (Root → Right → Left) by
      popping a node, storing its value, and pushing its left and right children
      onto the stack (right first, then left).
    - Continue until the stack is empty, ensuring all nodes are processed in
      this modified order.

    Related: Preorder Traversal.
    """

    # Function to perform postorder traversal on the tree
    def postorder(self, root):
        result = []  # to store the result

        nodeStack = []  # stack to process the nodes
        if root:
            nodeStack.append(root)  # push the root initially

        # Until the stack is empty
        while nodeStack:
            node = nodeStack.pop()  # get the top node

            result.append(node.data)  # add it to the list

            # Add its left child if it exists
            if node.left:
                nodeStack.append(node.left)

            # Add its right child if it exists
            if node.right:
                nodeStack.append(node.right)

        # Reverse the list to get the postorder traversal
        result.reverse()

        return result  # Return the result

# TC: O(N).
# SC: O(H).
