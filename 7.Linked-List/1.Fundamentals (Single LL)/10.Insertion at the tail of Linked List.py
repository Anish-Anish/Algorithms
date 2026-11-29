"""
Insertion at the tail of Linked List

Given the head of a singly linked list and an integer X, insert a node with
value X at the tail of the linked list and return the head of the modified list.

Example 1:
    Input: linkedList = [1, 2, 3], X = 7
    Output: [1, 2, 3, 7]
    Explanation:
        7 was added as the last node.

Example 2:
    Input: linkedList = [], X = 0
    Output: [0]
    Explanation:
        0 was added as the last/only node.

Constraints:
    0 <= number of nodes in the Linked List <= 1000
    0 <= ListNode.val <= 100
    0 <= X <= 100

Worked example:
    1. Start with 4 -> 8 and append 2. Follow 4's next link to reach the tail,
       8.
    2. Set the next link of 8 to the new node. The result is 4 -> 8 -> 2.

Source:
https://takeuforward.org/practice/dsa/insertion-at-the-tail-of-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Walk to the tail and append.
# Pattern: With only a head pointer, follow next until the final link is empty.


class Solution:
    """
    Steps:
    - Create a node for X and handle an empty list.
    - Walk to the last node and attach the new node there.

    Related: Deletion of the tail of Linked List.
    """

    # Function to insert a new node at the tail of the linked list
    def insertAtTail(self, head, X):
        if head is None:
            return ListNode(X)

        temp = head
        # Traversing until the last node
        while temp.next is not None:
            temp = temp.next

        newNode = ListNode(X)
        temp.next = newNode

        return head

# TC: O(N).
# SC: O(1).
