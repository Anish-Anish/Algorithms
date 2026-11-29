"""
Delete Tail of Doubly Linked List

Given the head of a doubly linked list, remove the node at the tail of the
linked list and return the head of the modified list.

The tail is the last node of the linked list.

Example 1:
    Input: head = [1, 2, 3]
    Output: head = [1, 2]
    Explanation:
        The node with value 3 was removed.

Example 2:
    Input: head = [7]
    Output: head = [ ]
    Explanation:
        Note that the head has null value after the removal.

Constraints:
    n == Number of nodes in the linked list
    1 <= n <= 100
    0 <= ListNode.val <= 100

Worked example:
    1. In 4 <-> 8 <-> 2, find the tail 2 and follow its prev link to 8.
    2. Clear the next link on 8. The result is 4 <-> 8.

Source:
https://takeuforward.org/practice/dsa/delete-tail-of-dll
"""


class ListNode:
    def __init__(self, data1=0, next1=None, prev1=None):
        self.val = data1
        self.next = next1
        self.prev = prev1


# =====================================================
# Solution:
# Approach: Find the tail and disconnect it through prev.
# Pattern: The tail's prev link provides the predecessor once the tail is found.


class Solution:
    """
    Steps:
    - Handle the empty and single-node cases.
    - Reach the final node, then clear its predecessor's next link.

    Related: Delete head of Doubly Linked List.
    """

    # Function to delete the tail of a doubly linked list
    def deleteTail(self, head):
        if head is None or head.next is None:
            return None  # Return None if list is empty or has only one node

        # Navigate to the tail of the linked list
        tail = head
        while tail.next is not None:
            tail = tail.next

        # Update the pointers
        newTail = tail.prev
        newTail.next = None
        tail.prev = None

        # Return head of modified list
        return head

# TC: O(N).
# SC: O(1).
