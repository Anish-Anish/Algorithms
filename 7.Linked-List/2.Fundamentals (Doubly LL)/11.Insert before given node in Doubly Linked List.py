"""
Insert before given node in Doubly Linked List

Given a node's reference within a doubly linked list and an integer X, insert a
node with value X before the given node in the linked list while preserving the
list's integrity.

You will only be given the node's reference, not the head of the list. It is
guaranteed that the given node will not be the head of the list.

Example 1:
    Input: head = [1, 2, 6], node = 6, X = 7
    Output: head = [1, 2, 7, 6]
    Explanation: Note that the head was not given to the function.

Example 2:
    Input: head = [7, 5, 15], node = 5, X = 10
    Output: head = [7, 10, 5, 15]
    Explanation: The node with value 5 was referenced, thus the new node was
        added before the given node.

Constraints:
    n == Number of nodes in the Linked List
    2 <= n <= 100
    0 <= ListNode.val <= 100
    0 <= X <= 100
    It is guaranteed the given node will be a part of a doubly linked list and
        will not be its head.

Worked example:
    1. Given the node 8 in 4 <-> 8 <-> 2, insert 6 before it.
    2. Read 8's prev link (4) and splice in 6 to form 4 <-> 6 <-> 8 <-> 2.

Source:
https://takeuforward.org/practice/dsa/insert-before-given-node-in-dll
"""


class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


# =====================================================
# Solution:
# Approach: Splice directly before the given node.
# Pattern: The target's prev link identifies its insertion point.


class Solution:
    """
    Steps:
    - Get the given node's predecessor.
    - Insert the new node between the two and set links in both directions.

    Related: Insert node before (kth node) in Doubly Linked List.
    """

    # Function to insert a new node before
    # given node in a doubly linked list
    def insertBeforeGivenNode(self, node, X):
        # Get node before the given node
        prev = node.prev

        # Create new node
        newNode = ListNode(X, prev, node)

        # Connect newNode
        prev.next = newNode
        node.prev = newNode

        # void function to just update
        return

# TC: O(1).
# SC: O(1).
