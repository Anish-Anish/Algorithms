"""
Insert node before head in Doubly Linked List

Given the head of a doubly linked list and an integer X, insert a node with
value X before the head of the linked list and return the head of the modified
list.

Example 1:
    Input: head = [1, 2, 3], X = 3
    Output: head = [3, 1, 2, 3]
    Explanation: 3 was added before the 1st node. Note that the head's value is
        changed.

Example 2:
    Input: head = [5], X = 7
    Output: head = [7, 5]

Constraints:
    n == Number of nodes in the Linked List
    1 <= n <= 100
    0 <= ListNode.val <= 100
    0 <= X <= 100

Worked example:
    1. To insert 2 before 4 <-> 8, point 2's next at 4.
    2. Set 4's prev to 2. Return the new head of 2 <-> 4 <-> 8.

Source:
https://takeuforward.org/practice/dsa/insert-node-before-head-in-dll
"""


class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


# =====================================================
# Solution:
# Approach: Prepend and set the old head's prev.
# Pattern: Adding a head requires a forward link and a matching backward link.


class Solution:
    """
    Steps:
    - Create the new node and link it to the old head.
    - Update the old head's prev and return the new head.

    Related: Delete head of Doubly Linked List.
    """

    # Function to insert a node before
    # head in a doubly linked list
    def insertBeforeHead(self, head, X):
        # Create new node which will be the new head
        newHead = ListNode(X, None, head)

        # Point the current head back to new one
        head.prev = newHead

        return newHead  # Return new head

# TC: O(1).
# SC: O(1).
