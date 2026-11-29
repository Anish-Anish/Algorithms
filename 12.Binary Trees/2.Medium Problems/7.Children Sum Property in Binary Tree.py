"""
Children Sum Property in Binary Tree

Given the root of a binary tree, return true if and only if every node’s value
is equal to the sum of the values stored in its left and right children.

For any missing ( null ) child, its value is treated as 0.

A leaf node automatically satisfies the rule because both children are null.

Example 1:
    Input: root = [1,4,3,5]
    Output: false
    Explanation:
        The root is 1, but its children sum to 4 + 3 = 7. Since 1 ≠ 7, the tree
        violates the property.

Example 2:
    Input: root = [10,4,6,1,3,2,4]
    Output: true
    Explanation:
        4 = 1 + 3
        6 = 2 + 4
        10 = 4 + 6
        All internal nodes satisfy the condition.

Constraints:
    1 <= n <= 10^4 (n = number of nodes `)
    -10^5 <= Node.val <= 10^5

Worked example:
    1. Root 5 has leaves 2 and 3. Their sum is 5.
    2. Leaves satisfy the rule, so the whole tree passes.

Source:
https://takeuforward.org/practice/dsa/children-sum-property-in-binary-tree
"""

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

# =====================================================
# Solution:
# Approach: Check every internal node against the sum of its children.
# Pattern: The test is local, so check the same rule throughout the tree.


class Solution:
    """
    Steps:
    - Return true if the root is null (empty tree satisfies the property).
    - Return true if the node is a leaf (both children null), since leaf nodes
      satisfy the property.
    - Recursively check the left and right subtrees.

    Related: Check for symmetrical BTs.
    """

    # Function to check children sum property
    def checkChildrenSum(self, root):
        # Return true if node is None
        if not root:
            return True
        # Return true if node is leaf
        if not root.left and not root.right:
            return True
        # Compute left and right child values
        leftVal = root.left.val if root.left else 0
        rightVal = root.right.val if root.right else 0
        # Check current node and recurse on children
        return (root.val == leftVal + rightVal) and \
               self.checkChildrenSum(root.left) and \
               self.checkChildrenSum(root.right)

# TC: O(n).
# SC: O(h).
