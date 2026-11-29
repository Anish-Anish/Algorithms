"""
Two sum in BST

Given the root of a binary search tree and an integer k.Return true if there
exist two elements in the BST such that their sum is equal to k otherwise false.

Example 1:
    Input: root = [5, 3, 6, 2, 4, null, 7] , k = 9
    Output: true
    Explanation:
        The BST contains multiple pair of nodes that sum up to k.
        3 + 6 => 9.
        5 + 4 => 9.
        2 + 7 => 9.

Example 2:
    Input: root = [5, 3, 6, 2, 4, null, 7] , k = 14
    Output: false
    Explanation:
        There is no pair in given BST that sum up to k.

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^4 <= Node.val <= 10^4
    -10^5 <= k <= 10^5

Worked example:
    1. With keys [2, 4, 6] and target 8, the extremes are 2 and 6.
    2. They sum to 8 and are distinct nodes, so return true.

Source:
https://takeuforward.org/practice/dsa/two-sum-in-bst
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeOptimal1:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class BSTIterator:
    def __init__(self, root, is_reverse):
        self.stack = []
        self.reverse = is_reverse
        self.pushAll(root)

    # Helper function to push all left or right nodes
    def pushAll(self, node):
        while node:
            self.stack.append(node)
            node = node.right if self.reverse else node.left

    # Check if there are more elements in the BST
    def hasNext(self):
        return len(self.stack) > 0

    # Get the next element in the inorder or reverse inorder traversal
    def next(self):
        node = self.stack.pop()
        if not self.reverse:
            self.pushAll(node.right)
        else:
            self.pushAll(node.left)
        return node.data

# =====================================================
# Brute:
# Approach: Search for complementary keys using the BST order.
# Pattern: Sorted traversal supports moving low and high candidates toward a.


class SolutionBrute:
    """
    Steps:
    - Execute an inorder traversal of the BST to generate a sorted list of
      elements. This traversal follows the pattern: left subtree -> root ->
      right subtree.
    - With the sorted list in hand, set one pointer at the start (left end) and
      another at the end (right end) of the list.
    - Adjust the pointers as follows.

    Related: BST iterator.
    """

    def twoSumBST(self, root, k):
        # Helper function to perform inorder traversal and get sorted elements
        def inorder(node):
            if not node:
                return []
            return inorder(node.left) + [node.data] + inorder(node.right)

        # Get sorted list of elements from BST
        sorted_elements = inorder(root)

        # Initialize two pointers
        left, right = 0, len(sorted_elements) - 1

        # Use two pointers to find if there is a pair with sum k
        while left < right:
            current_sum = sorted_elements[left] + sorted_elements[right]
            if current_sum == k:
                return True
            elif current_sum < k:
                left += 1
            else:
                right -= 1

        return False

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Search for complementary keys using the BST order.
# Pattern: Sorted traversal supports moving low and high candidates toward a.


class Solution:
    """
    Steps:
    - Initialize pointers 'i' and 'j' to the first and last elements of the
      BST's inorder traversal using the BSTIterator class.
    - Use the next() function to move pointer 'i' to larger values and the
      before() function to move pointer 'j' to smaller values within the BST.
    - Adjust the pointers based on their sum.

    Related: BST iterator.
    """

    def twoSumBST(self, root, k):
        if not root:
            return False

        # Initialize two iterators
        left_iter = BSTIterator(root, False)  # normal inorder
        right_iter = BSTIterator(root, True)  # reverse inorder

        i = left_iter.next()
        j = right_iter.next()

        while i < j:
            if i + j == k:
                return True
            elif i + j < k:
                i = left_iter.next()
            else:
                j = right_iter.next()

        return False

# TC: O(N).
# SC: O(N).
