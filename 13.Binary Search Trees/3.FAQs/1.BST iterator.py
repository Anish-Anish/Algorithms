"""
BST iterator

Implement the BSTIterator class that represents an iterator over the in-order
traversal of a binary search tree (BST):

BSTIterator(TreeNode root) Initializes an object of the BSTIterator class. The
root of the BST is given as part of the constructor. The pointer should be
initialized to a non-existent number smaller than any element in the BST.

boolean hasNext() Returns true if there exists a number in the traversal to the
right of the pointer, otherwise returns false.

int next() Moves the pointer to the right, then returns the number at the
pointer.

Notice that by initializing the pointer to a non-existent smallest number, the
first call to the next() will return the smallest element in the BST.

Assume that the next() calls will always be valid. That is, there will be at
least a next number in the in-order traversal when the next() is called.

Example 1:
    Input: [ "BSTIterator" , "next" , "next" , "hasNext" , "next" , "hasNext" ,
        "next" , "hasNext" , "next" , "hasNext" ] , root = [7, 3, 15, null,
        null, 9, 20]
    Output: [3, 7, true, 9, true, 15, true, 20, false]
    Explanation:
        BSTIterator bSTIterator = new BSTIterator([7, 3, 15, null, null, 9,
        20]);
        bSTIterator.next(); // return 3
        bSTIterator.next(); // return 7
        bSTIterator.hasNext(); // return True
        bSTIterator.next(); // return 9
        bSTIterator.hasNext(); // return True
        bSTIterator.next(); // return 15
        bSTIterator.hasNext(); // return True
        bSTIterator.next(); // return 20
        bSTIterator.hasNext(); // return False

Example 2:
    Input: [ "BSTIterator" , "next" , "next" , "next", "hasNext" , "next" ,
        "hasNext" ] , root = [7, 3, 15, null, null, 9, 20]
    Output: [3, 7, 9, true, 15, true]
    Explanation:
        BSTIterator bSTIterator = new BSTIterator([7, 3, 15, null, null, 9,
        20]);
        bSTIterator.next(); // return 3
        bSTIterator.next(); // return 7
        bSTIterator.next(); // return 9
        bSTIterator.hasNext(); // return True
        bSTIterator.next(); // return 15
        bSTIterator.hasNext(); // return True

Constraints:
    1 <= Number of Nodes <= 104
    At most 104 calls will be made to next and hasNext.
    0 <= Node.val <= 1054

Worked example:
    1. For root 4 with children 2 and 6, preload the path 4 -> 2.
    2. Successive next calls return 2, 4, then 6.

Source:
https://takeuforward.org/practice/dsa/bst-iterator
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

# =====================================================
# Brute:
# Approach: Maintain the pending left spine for lazy inorder iteration.
# Pattern: A stack lets each next call produce the next sorted value.


class BSTIteratorBrute:
    """
    Steps:
    - Execute an inorder traversal of the BST and store the node values in an
      array. This involves recursively visiting the left subtree, the current
      node, and then the right subtree.
    - In the BSTIterator() constructor, initialize an index variable to -1. This
      variable will keep track of the current position within the array.
    - Implement the next() function to increment the index by 1 and return the
      value at the updated index from the inorder traversal array.

    Related: Two sum in BST.
    """

    def __init__(self, root):
        # Initialize the BSTIterator with the root of the BST.
        # List to store inorder traversal values
        self.values = []
        # Index to track the current position
        self.index = -1
        # Perform inorder traversal and store values
        self.inorderTraversal(root)

    def hasNext(self):
        # Return True if there are more elements in the BST.
        return self.index + 1 < len(self.values)

    def next(self):
        # Return the next element in the BST.
        self.index += 1
        return self.values[self.index]

    def inorderTraversal(self, node):
        # Helper function to perform inorder traversal.
        if node is None:
            return
        self.inorderTraversal(node.left)
        self.values.append(node.data)
        self.inorderTraversal(node.right)

# TC: O(N).

# =====================================================
# Optimal:
# Approach: Maintain the pending left spine for lazy inorder iteration.
# Pattern: A stack lets each next call produce the next sorted value.


class BSTIterator:
    """
    Steps:
    - Use a stack (Last In First Out) within the constructor.
    - Start from the root and traverse to the leftmost node, pushing each
      encountered node onto the stack.
    - Pop the top element from the stack.

    Related: Two sum in BST.
    """

    def __init__(self, root):
        # Initialize the iterator on the root of the BST
        self.stack = []
        self._pushAll(root)

    def hasNext(self):
        # Returns true if there is a next element in the iterator
        return len(self.stack) > 0

    def next(self):
        # Returns the next smallest element in the BST
        temp = self.stack.pop()
        self._pushAll(temp.right)
        return temp.data

    def _pushAll(self, node):
        # Helper function to push all the left nodes onto the stack
        # type node: TreeNode

        while node is not None:
            self.stack.append(node)
            node = node.left

# TC: O(1).
# SC: O(H).
