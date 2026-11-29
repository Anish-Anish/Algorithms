"""
Delete head of Doubly Linked List

Given the head of a doubly linked list, remove the node at the head of the
linked list and return the head of the modified list.

The head is the first node of the linked list.

Example 1:
    Input: doublyLinkedList = [1, 2, 3]
    Output: [2, 3]
    Explanation:
        The node with value 1 was removed.

Example 2:
    Input: doublyLinkedList = [7]
    Output: [ ]
    Explanation:
        Note that the head has null value after the removal.

Constraints:
    n == Number of nodes in the linked list
    1 <= n <= 100
    0 <= ListNode.data <= 100

Worked example:
    1. In 4 <-> 8 <-> 2, promote 8, the successor of the old head 4.
    2. Clear 8's prev link and return the new head of 8 <-> 2.

Source:
https://takeuforward.org/practice/dsa/delete-head-of-dll
"""


class ListNode:
    def __init__(self, data1=0, next1=None, prev1=None):
        self.val = data1
        self.next = next1
        self.prev = prev1


# =====================================================
# Solution:
# Approach: Advance the head and clear its prev.
# Pattern: The new head of a doubly linked list has no predecessor.


class Solution:
    """
    Steps:
    - Return an empty list for zero or one node.
    - Promote the second node and clear its prev pointer.

    Related: Insert node before head in Doubly Linked List.
    """

    # Function to delete the head of the doubly linked list
    def deleteHead(self, head):
        if head is None or head.next is None:
            return None  # Return None if list is empty or has one node

        # Store current head as 'prev'
        prev = head
        # Move 'head' to next node
        head = head.next

        # Set 'prev' pointer
        head.prev = None

        # Set 'next' pointer
        prev.next = None

        # Return new head
        return head

# TC: O(1).
# SC: O(1).
