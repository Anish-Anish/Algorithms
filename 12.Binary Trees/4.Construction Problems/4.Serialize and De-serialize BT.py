"""
Serialize and De-serialize BT

Serialization is converting a data structure or object into a sequence of bits
so that it can be stored in a file or memory buffer, or transmitted across a
network connection link to be reconstructed later in the same or another
computer environment.

Design an algorithm to serialize and deserialize a binary tree. There is no
restriction on how your serialization/deserialization algorithm should work.
Ensure that a binary tree can be serialized to a string, and this string can be
deserialized to the original tree structure.

The encoded string should be as compact as possible.

Example 1:
    Input: root = [2, 1, 3]
    Output: [2, 1, 3]

Example 2:
    Input: root = [7, 3, 15, null, null, 9, 20]
    Output: [7, 3, 15, null, null, 9, 20]

Constraints:
    1 <= Number of Nodes <= 10^4
    0 <= Node.val <= 10^4

Worked example:
    1. Serialize root 4 with a left child 2 and an empty right side.
    2. The decoder reads the missing-child marker and restores the same
       one-sided tree.

Source:
https://takeuforward.org/practice/dsa/serialize-and-de-serialize-bt
"""

from collections import deque

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Encode values and missing children, then rebuild the links.
# Pattern: Null markers preserve shape even when values repeat.


class Solution:
    """
    Steps:
    - First, check if the tree is empty. If the root is null, return an empty
      string. Otherwise, initialize an empty string to hold the serialized data
      of the binary tree.
    - Utilize a queue for level-order traversal. Begin by initializing a queue
      and enqueueing the root node.
    - Continue this process until the queue is empty, and then return the final
      string which contains the complete serialized representation of the binary
      tree.

    Related: Construct a BT from Postorder and Inorder.
    """

    def serialize(self, root):
        # Encodes the tree into a single string.
        # :type root: TreeNode
        # :rtype: str
        if not root:
            return ""

        # Initialize an empty string to store the serialized data
        result = []
        # Use a queue for level-order traversal
        q = deque([root])

        # Perform level-order traversal
        while q:
            node = q.popleft()
            if node is None:
                result.append("#")
            else:
                result.append(str(node.data))
                # Push the left and right children to the queue for further
                # traversal
                q.append(node.left)
                q.append(node.right)

        # Return the serialized string
        return ",".join(result)

    def deserialize(self, data):
        # Decodes the encoded data to a tree.
        # :type data: str
        # :rtype: TreeNode
        if not data:
            return None

        # Use a deque to tokenize the serialized data
        data = deque(data.split(","))
        # Read the root value from the serialized data
        root = TreeNode(int(data.popleft()))

        # Use a queue for level-order traversal
        q = deque([root])

        # Perform level-order traversal to reconstruct the tree
        while q:
            node = q.popleft()

            # Read the value of the left child from the serialized data
            left_val = data.popleft()
            if left_val != "#":
                left_node = TreeNode(int(left_val))
                node.left = left_node
                q.append(left_node)

            # Read the value of the right child from the serialized data
            right_val = data.popleft()
            if right_val != "#":
                right_node = TreeNode(int(right_val))
                node.right = right_node
                q.append(right_node)

        # Return the reconstructed root of the tree
        return root

# TC: O(N).
# SC: O(N).
