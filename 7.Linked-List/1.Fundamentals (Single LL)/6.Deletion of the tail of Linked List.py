"""
Deletion of the tail of Linked List

Given the head of a singly linked list, delete the tail of the linked list and
return the head of the modified list.

The tail is the last node of the linked list.

Example 1:
    Input: linkedList = [1, 2, 3]
    Output: [1, 2]
    Explanation:
        The last node was removed.

Example 2:
    Input: linkedList = [1]
    Output: []
    Explanation:
        Note that the value of head is null here.

Constraints:
    1 <= number of nodes in the Linked List <= 1000
    0 <= ListNode.val <= 100

Worked example:
    1. For 4 -> 8 -> 2, walk until 8, whose successor 2 has no next node.
    2. Clear the next link on 8 to get 4 -> 8.

Source:
https://takeuforward.org/practice/dsa/deletion-of-the-tail-of-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Find the penultimate node and unlink the tail.
# Pattern: A singly linked list needs the predecessor to delete its tail.


class Solution:
    """
    Steps:
    - Return an empty list for zero or one node.
    - Find the node whose successor is the tail and clear its next pointer.

    Related: Insertion at the tail of Linked List.
    """

    # Function to delete the tail node of linked list
    def deleteTail(self, head):

        # If the list is empty or has only one node
        if head is None or head.next is None:
            return None  # Return None

        # Temporary pointer
        temp = head

        # Traverse to the second last
        # node in the list
        while temp.next.next is not None:
            temp = temp.next

        # Delete the last node
        temp.next = None

        # Return head of modified list
        return head

# TC: O(N).
# SC: O(1).
