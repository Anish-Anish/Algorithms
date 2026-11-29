"""
Removing given node in Doubly Linked List

Given a node's reference within a doubly linked list, remove that node from the
linked list while preserving the list's integrity.

You will only be given the node's reference, not the head of the list. It is
guaranteed that the given node will not be the head of the list.

Example 1:
    Input: head = [1, 3, 5], node = 3
    Output: [1, 5]
    Explanation:
        The referenced node with value 3 was removed.

Example 2:
    Input: head = [1, 3, 7], node = 7
    Output: head = [1, 3]
    Explanation:
        The referenced node with value 7 was removed.

Constraints:
    2 <= Number of nodes in the list <= 100
    0 <= ListNode.val <= 100
    Node is guaranteed to be a part of the linked list and will not be the head

Worked example:
    1. In 4 <-> 8 <-> 2, suppose the node 8 is given directly.
    2. Read 8's neighbors and join them in both directions: 4 <-> 2.

Source:
https://takeuforward.org/practice/dsa/removing-given-node-in-dll
"""


class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


# =====================================================
# Solution:
# Approach: Unlink the node using its two neighbors.
# Pattern: A non-head node can be removed directly when its reference is given.


class Solution:
    """
    Steps:
    - Read the target's prev and next links.
    - Point the predecessor forward and, if present, the successor backward.

    Related: Delete Kth Element of Doubly Linked List.
    """

    # Function to delete the given node
    # from doubly linked list
    def deleteGivenNode(self, node):
        prev = node.prev
        front = node.next

        # Edge case if the given node is the tail node
        if front is None:
            prev.next = None
            node.prev = None
            return

        # Disconnect node
        prev.next = front
        front.prev = prev

        # Set node's pointers to None
        node.next = None
        node.prev = None

# TC: O(1).
# SC: O(1).
