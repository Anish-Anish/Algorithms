"""
Kth Smallest and Largest element in BST

Given the root node of a binary search tree (BST) and an integer k.

Return the k^th smallest and largest value (1-indexed) of all values of the
nodes in the tree.

Return the 1^st integer as k^th smallest and 2^nd integer as k^th largest in the
returned array.

Example 1:
    Input: root = [3,1,4,null,2] , k = 1
    Output: [1, 4]
    Explanation:
        The 1^st smallest value in given BST is 1.
        The 1^st largest value in given BST is 4.

Example 2:
    Input: root = [5, 3, 6, 2, null, null, null, 1] , k = 3
    Output: [3, 3]
    Explanation:
        The 3^rd smallest value in given BST is 3.
        The 3^rd largest value in given BST is 3.

Constraints:
    The number of nodes in the tree is n.
    1 <= k <= n <= 10^4
    0 <= Node.val <= 10^5

Worked example:
    1. For keys [2, 4, 6, 8] and k = 2, inorder chooses 4.
    2. Reverse inorder chooses 6 as the second largest.

Source:
https://takeuforward.org/practice/dsa/kth-smallest-and-largest-element-in-bst
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

k = 1

# =====================================================
# Brute:
# Approach: Count ranks in sorted inorder and reverse inorder.
# Pattern: The Kth rank is a position in a sorted BST traversal.


class SolutionBrute:
    """
    Steps:
    - Begin by creating a list or vector to serve as a storage container for the
      values of the nodes present in the Binary Search Tree (BST).
    - Perform an inorder traversal of the BST utilizing the depth-first search
      (DFS) technique, during which each node's value should be added to the
      previously initialized array.
    - To identify the Kth smallest element, retrieve the element located at the
      index 'k - 1' of the sorted array, keeping in mind that array indexing
      begins at zero.

    Related: Delete a node in BST.
    """

    def kLargesSmall(self, root, k):
        # Helper function to perform an in-order traversal of the BST
        def inorder_traversal(node, values):
            if node:
                inorder_traversal(node.left, values)
                values.append(node.data)
                inorder_traversal(node.right, values)

        # List to store the node values
        values = []
        # Perform in-order traversal and collect values
        inorder_traversal(root, values)

        # Find the kth smallest and kth largest values
        kth_smallest = values[k - 1]
        kth_largest = values[-k]

        return [kth_smallest, kth_largest]

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Count ranks in sorted inorder and reverse inorder.
# Pattern: The Kth rank is a position in a sorted BST traversal.


class Solution:
    """
    Steps:
    - Count ranks in sorted inorder and reverse inorder.
    - The Kth rank is a position in a sorted BST traversal.

    Related: Delete a node in BST.
    """

    # Function to find the kth smallest element
    def kthSmallest(self, root, k):
        self.k = k
        self.result = None
        self.inorder(root)
        return self.result

    # Helper function for inorder traversal
    def inorder(self, node):
        if node is not None:
            self.inorder(node.left)
            self.k -= 1
            if self.k == 0:
                self.result = node.data
                return
            self.inorder(node.right)

    # Function to find the kth largest element
    def kthLargest(self, root, k):
        self.k = k
        self.result = None
        self.reverse_inorder(root)
        return self.result

    # Helper function for reverse inorder traversal
    def reverse_inorder(self, node):
        if node is not None:
            self.reverse_inorder(node.right)
            self.k -= 1
            if self.k == 0:
                self.result = node.data
                return
            self.reverse_inorder(node.left)

    # Function to return kth smallest and kth largest elements
    def kLargesSmall(self, root, k):
        return [self.kthSmallest(root, k), self.kthLargest(root, k)]

# TC: O(N).
# SC: O(H).
