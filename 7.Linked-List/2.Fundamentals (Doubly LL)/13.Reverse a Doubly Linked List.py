"""
Reverse a Doubly Linked List

You are given the head of a doubly linked list.

Reverse the list in-place and return the new head of the reversed list.

Example 1:
    Input: head = [10, 20, 30]
    Output: [30, 20, 10]

Example 2:
    Input: head = [1, 3, 5, 7, 9]
    Output: [9, 7, 5, 3, 1]

Constraints:
    1 <= number of nodes <= 10^6
    0 <= node.val <= 10^4

Worked example:
    1. Start with 4 <-> 8 <-> 2. Swap the prev and next links at 4, 8, and 2.
    2. The old tail 2 becomes the head, giving 2 <-> 8 <-> 4.

Source:
https://takeuforward.org/practice/dsa/reverse-a-doubly-linked-list
"""


class ListNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# =====================================================
# Recursive:
# Approach: Recursion with a next and prev swap at each node.
# Pattern: After a swap, prev points along the original forward direction.


class SolutionRecursive:
    """
    Steps:
    - Swap the current node's links.
    - Recurse through its new prev link until reaching the old tail.

    Related: Reverse a LL.
    """

    def reverseDLL(self, head):
        # Base case
        if not head:
            return None

        # Swap prev and next
        head.prev, head.next = head.next, head.prev

        # If prev is None after swap, it's the new head
        if head.prev is None:
            return head

        # Recursive call
        return self.reverseDLL(head.prev)

# TC: O(N).
# SC: O(N).


# =====================================================
# Iterative:
# Approach: Walk the list and swap next with prev.
# Pattern: Follow the swapped prev link toward the old tail.


class Solution:
    """
    Steps:
    - Swap both links at each node and advance through the swapped prev.
    - Return the new head once the traversal ends.

    Related: Reverse a LL.
    """

    def reverseDLL(self, head):
        # Current pointer
        current = head
        temp = None

        # Traverse and swap
        while current:
            temp = current.prev
            current.prev = current.next
            current.next = temp
            current = current.prev

        # Set new head
        if temp:
            head = temp.prev

        return head

# TC: O(N).
# SC: O(1).
