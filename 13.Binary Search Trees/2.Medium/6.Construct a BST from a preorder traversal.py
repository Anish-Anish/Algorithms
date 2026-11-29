"""
Construct a BST from a preorder traversal

Given an array of integers preorder, which represents the preorder traversal of
a BST (i.e., binary search tree), construct the tree and return its root.

It is guaranteed that it is always possible to find a binary search tree with
the given requirements for the given test cases.

Note : As there can be many possible correct answers, the compiler outputs true
if the solution is correct, else false.

Example 1:
    Input: preorder = [8, 5, 1, 7, 10, 12]
    Diagram:
                      8
              ┌───────┴───┐
              5          10
          ┌───┴───┐       └───┐
          1       7          12
    Output: [8, 5, 10, 1, 7, null, 12]
    Explanation:
        Below is the BST image

Example 2:
    Input: preorder = [1, 3]
    Diagram:
         1
         └──┐
            3
    Output: [1, null, 3]
    Explanation:
        Below is the BST image

Constraints:
    1 <= preorder.length <= 100
    1 <= preorder[i] <= 1000
    All the values of preorder are unique.

Worked example:
    1. For [4, 2, 1, 6], take 4 first. Keys 2 and 1 belong to its left subtree.
    2. The next value 6 belongs on the right of 4.

Source:
https://takeuforward.org/practice/dsa/construct-a-bst-from-a-preorder-traversal
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeBetter1:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeOptimal1:
     def __init__(self, val=0, left=None, right=None):
         self.data = val
         self.left = left
         self.right = right

# =====================================================
# Brute:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBrute(object):
    """
    Steps:
    - The first element of the preorder array is the root of the BST.
    - For each subsequent element in the preorder array, determine its position
      in the BST based on the following rules.
    - If the element is smaller than the root, it goes to the left subtree.

    Related: LCA in BST.
    """

    def bstFromPreorder(self, preorder):
        # :type preorder: List[int]
        # :rtype: TreeNode
        # Check if the preorder list is empty
        if not preorder:
            return None

        # The first element is the root
        root = TreeNode(preorder[0])
        stack = [root]

        # Iterate through the rest of the elements
        for value in preorder[1:]:
            node, child = stack[-1], TreeNode(value)

            # Adjust the stack and place the node in the right position
            while stack and stack[-1].data < value:
                node = stack.pop()

            # Insert node as left or right child
            if node.data < value:
                node.right = child
            else:
                node.left = child

            # Push the child node to the stack
            stack.append(child)

        return root

    # Function to print the tree in-order for testing
    def inorderTraversal(self, root):
        if root:
            self.inorderTraversal(root.left)
            print(root.data, end=" ")
            self.inorderTraversal(root.right)

# TC: O(N).
# SC: O(N).

# =====================================================
# Better:
# Approach: Use preorder root order with subtree bounds.
# Pattern: Preorder lets each root consume exactly the keys in its valid range.


class SolutionBetter:
    """
    Steps:
    - Sort the Preorder Array since the sorted version of the preorder array
      will give the inorder traversal of the BST.
    - With both preorder and inorder arrays, construct the BST by recursively
      determining the root and its subtrees.
    - Recursive Tree Construction: Use a helper function to recursively build
      the tree.

    Related: LCA in BST.
    """

    def bstFromPreorder(self, preorder):
        # Convert preorder to inorder by sorting
        inorder = sorted(preorder)

        # Create a map to store indices of elements in the inorder traversal
        inMap = {val: idx for idx, val in enumerate(inorder)}

        # Helper function to build the tree
        def buildTree(preStart, preEnd, inStart, inEnd):
            # Base case: if the start indices exceed the end indices, return
            # None
            if preStart > preEnd or inStart > inEnd:
                return None

            # Create the root node with the value at the current preorder index
            root_val = preorder[preStart]
            root = TreeNodeBetter1(root_val)
            inRoot = inMap[root_val]
            numsLeft = inRoot - inStart

            # Recursively build the left and right subtrees
            root.left = (
                buildTree(preStart + 1, preStart + numsLeft, inStart, inRoot -
                1)
            )
            root.right = (
                buildTree(preStart + numsLeft + 1, preEnd, inRoot + 1, inEnd)
            )

            return root

        # Call the helper function to build the tree
        return buildTree(0, len(preorder) - 1, 0, len(inorder) - 1)

# TC: O(N log N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Use preorder root order with subtree bounds.
# Pattern: Preorder lets each root consume exactly the keys in its valid range.


class Solution:
    """
    Steps:
    - Initialize an index pointer starting at the beginning of the preorder
      list.
    - Define a recursive function that constructs the BST by taking the current
      index, the preorder list, and an upper bound as parameters.
    - If the current index exceeds the length of the preorder list or the
      current element exceeds the upper bound, return null.

    Related: LCA in BST.
    """

    def bstFromPreorder(self, preorder):
        # Start the recursive function
        # with the first element as the root
        # and the entire range of valid numbers
        return self._bstFromPreorderHelper(preorder, float('inf'), [0])

    def _bstFromPreorderHelper(self, preorder, bound, index):
        # If all elements are used or the next element
        # is greater than the bound, return None
        if index[0] == len(preorder) or preorder[index[0]] > bound:
            return None

        # Create a new TreeNode with the current value
        root = TreeNodeOptimal1(preorder[index[0]])
        index[0] += 1

        # Recursively construct the left subtree
        # with the current value as the new bound
        root.left = self._bstFromPreorderHelper(preorder, root.data, index)

        # Recursively construct the right subtree
        # with the same bound as the parent's bound
        root.right = self._bstFromPreorderHelper(preorder, bound, index)

        # Return the constructed subtree's root
        return root

# TC: O(N).
