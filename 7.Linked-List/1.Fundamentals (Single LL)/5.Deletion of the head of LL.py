"""
Deletion of the head of LL

Given the head of a singly linked list, delete the head of the linked list and
return the head of the modified list. The head is the first node of the linked
list.

Note : Please note that this section might seem a bit difficult without prior
knowledge on what linkedList is, we will soon try to add basics concepts for
your ease! If you know the concepts already please go ahead to give a shot to
the problem. Cheers!

Example 1:
    Input: linkedList = [1, 2, 3]
    Output: [2, 3]
    Explanation:
        The first node was removed.

Example 2:
    Input: linkedList = [1]
    Output: []
    Explanation:
        Note that the head of the linked list gets changed.

Constraints:
    1 <= number of nodes in the Linked List <= 1000
    0 <= ListNode.data<= 100

Worked example:
    1. For 4 -> 8 -> 2, the head is 4 and its successor is 8.
    2. Use 8 as the new head. The list is now 8 -> 2.

Source:
https://takeuforward.org/practice/dsa/deletion-of-the-head-of-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Advance the head.
# Pattern: Deleting the first node changes the entry point to the list.


class Solution:
    """
    Steps:
    - Handle an empty list.
    - Return the old head's successor as the new head.

    Related: Insertion at the head of Linked List.
    """

    # Function to delete the head node of the linked list
    def deleteHead(self, head):
        # If list is empty, nothing to delete
        if head is None:
            return None

        # Set temporary pointer
        temp = head

        # Update head to the next node
        head = head.next

        # Delete original head
        del temp

        # Return new head
        return head

# TC: O(1).
# SC: O(1).
