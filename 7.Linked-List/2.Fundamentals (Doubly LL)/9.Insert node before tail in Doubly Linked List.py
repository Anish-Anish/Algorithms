"""
Insert node before tail in Doubly Linked List

Given the head of a doubly linked list and an integer X, insert a node with
value X before the tail of the linked list and return the head of the modified
list.

Example 1:
    Input: head = [1, 2, 4], X = 3
    Output: head = [1, 2, 3, 4]
    Explanation: 3 was added before the last node.

Example 2:
    Input: head = [4], X = 6
    Output: head = [6, 4]
    Explanation: 6 was added before 4, note that the head was changed as a
        result.

Constraints:
    n == Number of nodes in the Linked List
    1 <= n <= 100
    0 <= ListNode.val <= 100
    0 <= X <= 100

Worked example:
    1. To insert 6 before the tail of 4 <-> 8 <-> 2, find tail 2 and predecessor
       8.
    2. Insert 6 between them, producing 4 <-> 8 <-> 6 <-> 2.

Source:
https://takeuforward.org/practice/dsa/insert-node-before-tail-in-dll
"""


class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


# =====================================================
# Solution:
# Approach: Find the tail and splice before it.
# Pattern: Use prev to find the insertion point once the tail is located.


class Solution:
    """
    Steps:
    - Handle the single-node case by prepending.
    - Walk to the tail and connect the new node to both neighbors.

    Related: Insert node before (kth node) in Doubly Linked List.
    """

    # Function to insert a node before tail of a doubly linked list
    def insertBeforeTail(self, head, X):
        # Edge case
        if head.next is None:
            # Create new node with data as X
            newHead = ListNode(X, None, head)
            head.prev = newHead
            return newHead

        # Create pointer tail
        tail = head
        while tail.next is not None:
            tail = tail.next

        # Keep track of node before tail using prev
        prev = tail.prev

        # Create new node with value X
        newNode = ListNode(X, prev, tail)

        # Join the new node
        prev.next = newNode
        tail.prev = newNode

        # Return updated linked list
        return head

# TC: O(N).
# SC: O(1).
