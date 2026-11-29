"""
Inorder successor and predecessor in BST

Given the root node of a binary search tree (BST) and an integer key. Return the
Inorder predecessor and successor of the given key from the provided BST.

Note: key will always present in given BST.

If predecessor or successor is missing then return -1.

Example 1:
    Input: root = [5, 2, 10, 1, 4, 7, 12] , key = 10
    Diagram:
                      5
              ┌───────┴───────┐
              2              10
          ┌───┴───┐       ┌───┴───┐
          1       4       7      12
    Output: [7, 12]
    Explanation:

Example 2:
    Input: root = [5, 2, 10, 1, 4, 7, 12] , key = 12
    Diagram:
                      5
              ┌───────┴───────┐
              2              10
          ┌───┴───┐       ┌───┴───┐
          1       4       7      12
    Output: [10, -1]
    Explanation:

Constraints:
    1 <= Number of Nodes <= 10^4
    1 <= Node.val <= 10^5
    All the values Node.val are unique.

Worked example:
    1. For key 4 in the BST with keys [2, 4, 6], the lower neighbor is 2.
    2. The upper neighbor is 6.

Source:
https://takeuforward.org/practice/dsa/inorder-successor-and-predecessor-in-bst
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeBetter1:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class TreeNodeOptimal1:
    def __init__(self, x):
        self.data = x
        self.left = None
        self.right = None

# =====================================================
# Brute:
# Approach: Track lower and upper neighbors during BST search.
# Pattern: The closest keys below and above the target are its sorted.


class SolutionBrute:
    """
    Steps:
    - Track lower and upper neighbors during BST search.
    - The closest keys below and above the target are its sorted neighbors.

    Related: Construct a BST from a preorder traversal.
    """

    def succPredBST(self, root, key):
        sortedList = []
        # Perform in-order traversal to get the sorted list of node values
        self.inorderTraversal(root, sortedList)

        predecessor = -1
        successor = -1

        # Find the key in the inorder list using binary search
        ind = self.binarySearch(sortedList, key)

        if ind > 0:
            predecessor = sortedList[ind - 1]
        if ind < len(sortedList) - 1:
            successor = sortedList[ind + 1]

        return [predecessor, successor]

    # Helper function to perform in-order traversal
    def inorderTraversal(self, node, sortedList):
        if not node:
            return
        self.inorderTraversal(node.left, sortedList)
        sortedList.append(node.data)
        self.inorderTraversal(node.right, sortedList)

    # Helper function to perform binary search
    def binarySearch(self, arr, key):
        low, high = 0, len(arr) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if arr[mid] == key:
                return mid
            elif arr[mid] < key:
                low = mid + 1
            else:
                high = mid - 1
        return -1

# TC: O(N).
# SC: O(N).

# =====================================================
# Better:
# Approach: Track lower and upper neighbors during BST search.
# Pattern: The closest keys below and above the target are its sorted.


class SolutionBetter:
    """
    Steps:
    - Track lower and upper neighbors during BST search.
    - The closest keys below and above the target are its sorted neighbors.

    Related: Construct a BST from a preorder traversal.
    """

    def succPredBST(self, root, key):
        predecessor, successor = -1, -1
        prev = [None]

        def inorderTraversal(node):
            nonlocal predecessor, successor
            if not node:
                return

            # Traverse left
            inorderTraversal(node.left)

            # Process current node
            if prev[0] and prev[0].data < key:
                predecessor = prev[0].data  # last node smaller than key
            if successor == -1 and node.data > key:
                successor = node.data  # first node greater than key

            prev[0] = node

            # Traverse right
            inorderTraversal(node.right)

        inorderTraversal(root)
        return [predecessor, successor]

# TC: O(N).
# SC: O(H).

# =====================================================
# Optimal:
# Approach: Track lower and upper neighbors during BST search.
# Pattern: The closest keys below and above the target are its sorted.


class Solution:
    """
    Steps:
    - Track lower and upper neighbors during BST search.
    - The closest keys below and above the target are its sorted neighbors.

    Related: Construct a BST from a preorder traversal.
    """

    def succPredBST(self, root: TreeNodeOptimal1, key: int):
        predecessor = None
        successor = None
        curr = root

        while curr:
            if key > curr.data:
                # Current node could be predecessor
                predecessor = curr
                curr = curr.right
            elif key < curr.data:
                # Current node could be successor
                successor = curr
                curr = curr.left
            else:
                # Found the node
                # Check left subtree for predecessor
                if curr.left:
                    temp = curr.left
                    while temp.right:
                        temp = temp.right
                    predecessor = temp

                # Check right subtree for successor
                if curr.right:
                    temp = curr.right
                    while temp.left:
                        temp = temp.left
                    successor = temp
                break

        predVal = predecessor.data if predecessor else -1
        succVal = successor.data if successor else -1

        return [predVal, succVal]

# TC: O(H).
# SC: O(1).
