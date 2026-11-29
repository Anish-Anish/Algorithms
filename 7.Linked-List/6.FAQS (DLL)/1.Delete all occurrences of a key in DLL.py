"""
Delete all occurrences of a key in DLL

Given the head of a doubly linked list and an integer target. Delete all nodes
in the linked list with the value target and return the head of the modified
linked list.

Example 1:
    Input: head -> 1 <-> 2 <-> 3 <-> 1 <-> 4, target = 1
    Output: head -> 2 <-> 3 <-> 4
    Explanation: All nodes with the value 1 were removed.

Example 2:
    Input: head -> 2 <-> 3 <-> -1 <-> 4 <-> 2, target = 2
    Output: head -> 3 <-> -1 <-> 4
    Explanation: All nodes with the value 2 were removed.
        Note that the value of head is changed.

Constraints:
    0 <= number of nodes in the linked list <= 10^5
    -10^4 <= ListNode.val <= 10^4
    -10^4 <= target <= 10^4

Worked example:
    1. In 8 <-> 4 <-> 8 <-> 2, delete every 8. Move the head to 4 after the
       first removal.
    2. Join 4 and 2 around the second 8. The result is 4 <-> 2.

Source:
https://takeuforward.org/practice/dsa/delete-all-occurrences-of-a-key-in-dll
"""


class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev


# =====================================================
# Solution:
# Approach: Single pass that reconnects both neighbors of every match.
# Pattern: Save the successor before unlinking to handle consecutive matches.


class Solution:
    """
    Steps:
    - Scan for the target, adjusting the head for leading matches.
    - Reconnect the existing neighbors and continue from the saved successor.

    Related: Remove duplicates from sorted DLL.
    """

    # Function to delete all occurrences of a target value
    def deleteAllOccurrences(self, head, target):
        temp = head

        while temp is not None:
            if temp.val == target:
                # Update head if needed
                if temp == head:
                    head = temp.next

                nextNode = temp.next
                prevNode = temp.prev

                # Update next node's previous
                if nextNode is not None:
                    nextNode.prev = prevNode

                # Update previous node's next
                if prevNode is not None:
                    prevNode.next = nextNode

                # Delete the current node
                temp = nextNode
            else:
                temp = temp.next

        return head

# TC: O(N).
# SC: O(1).
