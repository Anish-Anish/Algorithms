"""
Insertion at the head of Linked List

Given the head of a singly linked list and an integer X, insert a node with
value X at the head of the linked list and return the head of the modified list.

Example 1:
    Input: linkedList = [1, 2, 3], X = 7
    Output: [7, 1, 2, 3]
    Explanation:
        7 was added as the 1st node.

Example 2:
    Input: linkedList = [], X = 7
    Output: [7]
    Explanation:
        7 was added as the 1st node.

Constraints:
    0 <= number of nodes in the Linked List <= 1000
    0 <= ListNode.val <= 100
    0 <= X <= 100

Worked example:
    1. Start with 4 -> 8 and insert 2. Set the new 2's next link to 4.
    2. Return 2 as the head of 2 -> 4 -> 8.

Source:
https://takeuforward.org/practice/dsa/insertion-at-the-head-of-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Prepend a newly allocated node.
# Pattern: To prepend, point the new node at the current head.


class Solution:
    """
    Steps:
    - Create a node containing X.
    - Point its next link at the old head and return the new node.

    Related: Deletion of the head of LL.
    """

    # Function to insert at head
    def insertAtHead(self, head, X):
        # Creating a new node
        newnode = ListNode(X)

        # Making next of newly created node to
        # point to the head of the LinkedList
        newnode.next = head

        # Making newly created node as head
        head = newnode

        # Return the head of modified list
        return head

# TC: O(1).
# SC: O(1).
