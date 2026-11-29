"""
Minimum and Maximum in BST

You are given the root of a Binary Search Tree (BST) containing integer values.

Your task is to find the minimum and maximum values present in the BST.

In a Binary Search Tree:

All values in the left subtree of a node are smaller than the node's value.

All values in the right subtree of a node are greater than the node's value.

Return the minimum and maximum values present in the BST, as a 2-element
array/list, where the first element is the minimum value and the second element
is the maximum value:

Example 1:
    Input: root = [8, 3, 12, 1, 6, 10, 14]
    Diagram:
                      8
              ┌───────┴───────┐
              3              12
          ┌───┴───┐       ┌───┴───┐
          1       6      10      14
    Output: [1, 14]
    Explanation: The smallest value in the BST is 1, and the largest value is
        14. Therefore, the answer is [1, 14].

Example 2:
    Input: root = [20, 10, 30, 5, 15, 25, 40, null, 7]
    Diagram:
                         20
                  ┌───────┴───────┐
                 10              30
          ┌───────┴───┐       ┌───┴───┐
          5          15      25      40
          └───┐
              7
    Output: [5, 40]
    Explanation: Following the leftmost path gives the minimum value 5, while
        following the rightmost path gives the maximum value 40. Therefore, the
        answer is [5, 40].

Constraints:
    1 <= number of nodes <= 10^5
    -10^9 <= Node.val <= 10^9
    All node values are unique.
    The given tree is a valid Binary Search Tree.

Worked example:
    1. For root 4 with children 2 and 6, the leftmost value is 2.
    2. The rightmost value is 6, giving extremes 2 and 6.

Source:
https://takeuforward.org/practice/dsa/minimum-and-maximum-in-bst
"""

class TreeNode:
    # Creates a tree node with the given value.
    def __init__(self, val: int) -> None:
        self.val: int = val
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None

# =====================================================
# Brute Force:
# Approach: Follow left links for the minimum and right links for maximum.
# Pattern: BST extremes are at the ends of the two outer branches.


class SolutionBruteForce:
    """
    Steps:
    - Follow left links for the minimum and right links for maximum.
    - BST extremes are at the ends of the two outer branches.

    Related: Floor and Ceil in a BST.
    """

    # Returns the minimum and maximum values in the BST.
    def findMinMax(self, root: TreeNode) -> list[int]:
        minimum_value: int = root.val
        maximum_value: int = root.val
        nodes: list[TreeNode] = [root]

        # Visit every stored node because this approach checks the full tree.
        while nodes:
            current: TreeNode = nodes.pop()

            # The current value is smaller than every value checked so far.
            if current.val < minimum_value:
                minimum_value = current.val

            # The current value is larger than every value checked so far.
            if current.val > maximum_value:
                maximum_value = current.val

            # The left child exists and still needs to be checked.
            if current.left is not None:
                nodes.append(current.left)

            # The right child exists and still needs to be checked.
            if current.right is not None:
                nodes.append(current.right)

        return [minimum_value, maximum_value]

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Follow left links for the minimum and right links for maximum.
# Pattern: BST extremes are at the ends of the two outer branches.


class Solution:
    """
    Steps:
    - Follow left links for the minimum and right links for maximum.
    - BST extremes are at the ends of the two outer branches.

    Related: Floor and Ceil in a BST.
    """

    # Returns the minimum and maximum values in the BST.
    def findMinMax(self, root: TreeNode) -> list[int]:
        minimum_node: TreeNode = root
        maximum_node: TreeNode = root

        # Follow left children until the smallest value is reached.
        while minimum_node.left is not None:
            minimum_node = minimum_node.left

        # Follow right children until the largest value is reached.
        while maximum_node.right is not None:
            maximum_node = maximum_node.right

        return [minimum_node.val, maximum_node.val]

# TC: O(H).
# SC: O(1).
