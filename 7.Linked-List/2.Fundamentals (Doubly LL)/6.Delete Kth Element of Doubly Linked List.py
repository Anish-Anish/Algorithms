"""
Delete Kth Element of Doubly Linked List

Given the head of a doubly linked list and an integer k, remove the node at the
k^th position of the linked list and return the head of the modified list.

Example 1:
    Input: head = [2, 5, 7, 9], k = 2
    Output: head = [2, 7, 9]
    Explanation:
        The node with value 5 was removed.

Example 2:
    Input: head = [2, 5, 7], k = 1
    Output: head = [5, 7]
    Explanation:
        The node with value 2 was removed, note that the head was modified.

Constraints:
    n == Number of nodes in the linked list
    1 <= n <= 100
    0 <= ListNode.val <= 100
    1 <= k <= n

Worked example:
    1. For 4 <-> 8 <-> 2 and K = 2, locate 8, whose neighbors are 4 and 2.
    2. Set the next link of 4 to 2 and the prev link of 2 to 4.

Source:
https://takeuforward.org/practice/dsa/delete-kth-element-of-dll
"""


class ListNode:
    def __init__(self, data1=0, next1=None, prev1=None):
        self.val = data1
        self.next = next1
        self.prev = prev1


# =====================================================
# Solution:
# Approach: Locate by index and reconnect both neighbors.
# Pattern: In a doubly linked list, fix both directions after removing a node.


class Solution:
    """
    Steps:
    - Count forward to the Kth node.
    - Handle a head or tail deletion, or connect the two interior neighbors.

    Related: Removing given node in Doubly Linked List.
    """

    # Function to remove the Kth element
    def deleteKthElement(self, head, k):
        # If the list is empty, return None
        if head is None:
            return None

        count = 0
        kNode = head

        # Traverse the list
        while kNode is not None:
            count += 1
            if count == k:
                break
            kNode = kNode.next

        # If k is larger than the list size
        if kNode is None:
            return head

        # Update the pointers
        prev = kNode.prev
        front = kNode.next

        # If node to be deleted is the only node in the list
        if prev is None and front is None:
            return None

        # If node to be deleted is head of the list
        elif prev is None:
            head = front
            front.prev = None

        # If node to be deleted is tail of the list
        elif front is None:
            prev.next = None

        # If node to be deleted is in the middle of the list
        else:
            prev.next = front
            front.prev = prev

        # Return modified list head
        return head

# TC: O(k).
# SC: O(1).
