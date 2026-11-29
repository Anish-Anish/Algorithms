"""
Delete the middle node in LL

Given the head of a non-empty singly linked list containing integers, delete the
middle node of the linked list. Return the head of the modified linked list.

The middle node of a linked list of size n is the (⌊n / 2⌋ + 1)^th node from the
start using 1-based indexing, where ⌊x⌋ denotes the largest integer less than or
equal to x.

Example 1:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5
    Output: head -> 1 -> 2 -> 4 -> 5
    Explanation: n = 5.
        ⌊n / 2⌋ + 1 = 3, therefore middle node has index 3 and so the node with
        value 3 was deleted.

Example 2:
    Input: head -> 7 -> 6 -> 5 -> 4
    Output: head -> 7 -> 6 -> 4
        Expl anation: n = 4.
        ⌊n / 2⌋ + 1 = 3, therefore middle node has index 3 and so the node with
        value 5 was deleted.

Constraints:
    1 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 10^4

Worked example:
    1. For 4 -> 8 -> 2 -> 6, the second middle is 2 and its predecessor is 8.
    2. Bypass 2 by pointing 8 to 6, yielding 4 -> 8 -> 6.

Source:
https://takeuforward.org/practice/dsa/delete-the-middle-node-in-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Count nodes and bypass index length // 2.
# Pattern: A positional deletion needs the node immediately before the target.


class SolutionBrute:
    """
    Steps:
    - Count the list nodes and handle a single node separately.
    - Walk to just before the middle and bypass it.

    Related: Find Middle of Linked List.
    """

    # Function to delete middle node of linked list
    def deleteMiddle(self, head):
        # Edge case: if the list is empty
        # or has only one node, return null
        if not head or not head.next:
            return None

        # Temporary node to traverse
        temp = head

        # Variable to store number of nodes
        n = 0

        # Loop to count the number of nodes
        # in the linked list
        while temp:
            n += 1
            temp = temp.next

        # Index of the middle node
        middleIndex = n // 2

        # Reset temporary node
        # to beginning of linked list
        temp = head

        # Loop to find the node
        # just before the middle node
        for _ in range(1, middleIndex):
            temp = temp.next

        # If the middle node is found
        if temp.next:
            # Create pointer to the middle node
            middle = temp.next

            # Adjust pointers to skip middle node
            temp.next = temp.next.next

            # Free the memory allocated
            # to the middle node
            del middle

        # Return the head of the modified linked list
        return head

# TC: O(N + N/2).
# SC: O(1).


# =====================================================
# Optimal:
# Approach: Slow and fast pointers with a one-step offset.
# Pattern: Offset fast so slow stops at the middle's predecessor.


class Solution:
    """
    Steps:
    - Handle an empty or single-node list.
    - Advance the pointers and bypass the node after slow.

    Related: Find Middle of Linked List.
    """

    # Function to delete the middle node of a linked list
    def deleteMiddle(self, head):
        # If the list is empty or has only one node,
        # return None as there is no middle node to delete
        if not head or not head.next:
            return None

        # Initialize slow and fast pointers
        slow = head
        fast = head.next.next

        # Move 'fast' pointer twice as fast as 'slow'
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Delete the middle node by skipping it
        slow.next = slow.next.next
        return head

# TC: O(N/2).
# SC: O(1).
