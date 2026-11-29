"""
Maximum path sum

In a binary tree, a path is a list of nodes where there is an edge between every
pair of neighbouring nodes. A node may only make a single appearance in the
sequence.

The total of each node's values along a path is its path sum. Return the largest
path sum of all non-empty paths given the root of a binary tree.

Note: The path does not have to go via the root.

Example 1:
    Input: root = [20, 9, -10, null, null, 15, 7]
    Diagram:
              20
          ┌────┴─────────┐
          9             -10
                    ┌────┴────┐
                   15         7
    Output: 34
    Explanation: The path from node 15 to node 9 has maximum path sum.
        The path is 15 -> -10 -> 20 -> 9.

Example 2:
    Input: root = [-10, 9, 20, null, null, 15, 7]
    Diagram:
              -10
          ┌────┴─────────┐
          9             20
                    ┌────┴────┐
                   15         7
    Output: 42
    Explanation: The path from node 15 to node 7 has maximum path sum.
        The path is 15 -> 20 -> 7.

Constraints:
    1 <= Number of Nodes <= 3*10^4
    -10^3 <= Node.val <= 10^3

Worked example:
    1. For root 4 with children -2 and 6, discard the negative contribution.
    2. The path 4 -> 6 sums to 10.

Source:
https://takeuforward.org/practice/dsa/maximum-path-sum-
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Keep the best through-node sum and return one branch.
# Pattern: A path can use both branches at its turn, but extend through only.


class Solution:
    """
    Steps:
    - Begin by defining a recursive function designed to calculate the maximum
      path sum for each subtree rooted at a given node. If the current node is
      null, return 0, as there is no valid path through a null node.

    Related: Diameter of Binary Tree.
    """

    def findMaxPathSum(self, root, maxi):
        # Base case: If the current node is null, return 0
        if not root:
            return 0

        # Calculate the maximum path sum
        # for the left and right subtrees
        leftMaxPath = max(0, self.findMaxPathSum(root.left, maxi))
        rightMaxPath = max(0, self.findMaxPathSum(root.right, maxi))

        # Update the overall maximum
        # path sum including the current node
        maxi[0] = max(maxi[0], leftMaxPath + rightMaxPath + root.val)

        # Return the maximum sum considering
        # only one branch (either left or right)
        # along with the current node
        return max(leftMaxPath, rightMaxPath) + root.val

    def maxPathSum(self, root):
        # Initialize maxi to the
        # minimum possible integer value
        maxi = [float('-inf')]

        # Call the recursive function to
        # find the maximum path sum
        self.findMaxPathSum(root, maxi)

        # Return the final maximum path sum
        return maxi[0]

# TC: O(N).
# SC: O(1).
