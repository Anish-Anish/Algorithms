"""
Find the length of the Linked List

You are given the head of a singly linked list. Your task is to return the
number of nodes in the linked list.

Example 1:
    Input: head = [1, 2, 3, 4, 5]
    Output: 5

Example 2:
    Input: head = [8, 6]
    Output: 2

Constraints:
    0 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 10^4

Worked example:
    1. Start at 4 -> 8 -> 2 with count 0. Visit 4, 8, and 2 in order.
    2. After the third increment, the next pointer is empty. Return 3.

Source:
https://takeuforward.org/practice/dsa/find-the-length-of-the-linked-list
"""


class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None


# =====================================================
# Solution:
# Approach: Linear traversal with a counter.
# Pattern: A plain linked list has no stored length, so count each visited node.


class Solution:
    """
    Steps:
    - Start the count at zero.
    - Follow next and increment once per node until the pointer is empty.

    Related: Traversal in Linked List.
    """

    def getLength(self, head):
        # Initialize counter
        count = 0

        # Traverse linked list
        while head:
            count += 1       # Increment for each node
            head = head.next # Move to next node

        # Return total count
        return count

# TC: O(n).
# SC: O(1).
