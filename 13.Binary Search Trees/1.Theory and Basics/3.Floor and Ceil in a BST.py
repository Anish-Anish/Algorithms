"""
Floor and Ceil in a BST

Given a root of binary search tree and a key(node) value, find the floor and
ceil value for that particular key value.

Floor Value Node: Node with the greatest data lesser than or equal to the key
value.

Ceil Value Node: Node with the smallest data larger than or equal to the key
value.

If a particular floor or ceil value is not present then output -1.

Example 1:
    Input: root = [8, 4, 12, 2, 6, 10, 14] , key = 11
    Diagram:
                      8
              ┌───────┴───────┐
              4              12
          ┌───┴───┐       ┌───┴───┐
          2       6      10      14
    Output: [10, 12]
    Explanation:

Example 2:
    Input: root = [8, 4, 12, 2, 6, 10, 14] , key = 15
    Diagram:
                      8
              ┌───────┴───────┐
              4              12
          ┌───┴───┐       ┌───┴───┐
          2       6      10      14
    Output: [14, -1]
    Explanation:

Constraints:
    1 <= Number of Nodes <= 5000
    1 <= Node.val <= 10^7
    1 <= key <= 10^7

Worked example:
    1. Search for 5 in a BST containing 2, 4, and 6.
    2. At 4 record floor 4, then at 6 record ceil 6.

Source:
https://takeuforward.org/practice/dsa/floor-and-ceil-in-a-bst
"""

class TreeNode(object):
     def __init__(self, val=0, left=None, right=None):
         self.data = val
         self.left = left
         self.right = right

# =====================================================
# Floor:
# Approach: Track the closest lower and upper keys during search.
# Pattern: The last feasible comparison on each side is a bound candidate.


class SolutionFloor:
    """
    Steps:
    - Initialize a variable floor to -1 to store the floor value initially.
    - Traverse the Binary Search Tree starting from the root and continue until
      reaching the end of the tree or finding the key. At each node.
    - If the key value equals the node’s value, assign it as the floor value and
      return.

    Related: Search in BST.
    """

    def floorCeilOfBST(self, root, key):
        # Initialize floor and ceil values to -1, indicating not found
        floor = -1
        ceil = -1

        # Find the floor value

		# Start from the root of the BST
        current = root
        while current:
			# If the key matches the current node's value
            if current.data == key:
				# Set floor to this value
                floor = current.data
                break
            # If the key is greater than the current node's value
            # Update floor to the current node's value
            # If the key is smaller than the current node's value
            # Move to the left subtree to find a smaller value
            elif current.data < key:
                floor = current.data
                current = current.right
            else:
                current = current.left

        # Find the ceil value

		# Reset current to start from the root again
        current = root
        while current:
			# If the key matches the current node's value
            if current.data == key:
				# Set ceil to this value
                ceil = current.data
                break
            # If the key is smaller than the current node's value
            # Update ceil to the current node's value
            # If the key is greater than the current node's value
            # Move to the right subtree to find a larger value
            elif current.data > key:
                ceil = current.data
                current = current.left
            else:
                current = current.right

        # Return floor and ceil values as a list
        return [floor, ceil]

# TC: O(H).
# SC: O(1).

# =====================================================
# Ceiling:
# Approach: Track the closest lower and upper keys during search.
# Pattern: The last feasible comparison on each side is a bound candidate.


class Solution:
    """
    Steps:
    - Initialize a variable ceil to -1 to store the ceiling value initially.
    - Traverse the Binary Search Tree starting from the root and continue until
      reaching the end of the tree or finding the key. At each node.
    - If the key value matches the node’s value, assign it as the ceiling value
      and return.

    Related: Search in BST.
    """

    def floorCeilOfBST(self, root, key):
        # Initialize floor and ceil values to -1, indicating not found
        floor = -1
        ceil = -1

        # Find the floor value

		# Start from the root of the BST
        current = root
        while current:
			# If the key matches the current node's value
            if current.data == key:
				# Set floor to this value
                floor = current.data
                break
            # If the key is greater than the current node's value
            # Update floor to the current node's value
            # If the key is smaller than the current node's value
            # Move to the left subtree to find a smaller value
            elif current.data < key:
                floor = current.data
                current = current.right
            else:
                current = current.left

        # Find the ceil value

		# Reset current to start from the root again
        current = root
        while current:
			# If the key matches the current node's value
            if current.data == key:
				# Set ceil to this value
                ceil = current.data
                break
            # If the key is smaller than the current node's value
            # Update ceil to the current node's value
            # If the key is greater than the current node's value
            # Move to the right subtree to find a larger value
            elif current.data > key:
                ceil = current.data
                current = current.left
            else:
                current = current.right

        # Return floor and ceil values as a list
        return [floor, ceil]

# TC: O(H).
# SC: O(1).
