"""
Insertion before the value X in Linked List

Given the head of a singly linked list and two integers X and val.

Insert a node with value val before the node with value X in the linked list and
return the head of the modified list.

Example 1:
    Input: linkedList = [1, 2, 3], X = 2, val = 5
    Output: [1, 5, 2, 3]
    Explanation:
        The node with value 5 was added before the node with value 2

Example 2:
    Input: linkedList = [1, 2, 3], X = 7, val = 5
    Output: [1, 2, 3]
    Explanation:
        No node was added as X was not found in the list.

Constraints:
    n == number of nodes in the Linked List
    1 <= n <= 1000
    0 <= ListNode.val <= 100
    0 <= X <= 100
    0 <= val <= 100
    Number of nodes with value X is 0 or 1

Worked example:
    1. In 4 -> 8 -> 2, insert 6 before the first occurrence of X = 8.
    2. The previous node is 4. Point it to 6 and point 6 to 8.

Source:
https://takeuforward.org/practice/dsa/insertion-before-the-value-x-in-ll
"""


class ListNode:
    def __init__(self, x=0, next=None):
        self.data = x
        self.next = next


# =====================================================
# Solution:
# Approach: Find the predecessor of the first matching value.
# Pattern: Insert before a value by examining the next node during traversal.


class Solution:
    """
    Steps:
    - If the head matches, prepend the node.
    - Otherwise link the new node between the first match and its predecessor.

    Related: Insertion at the Kth position of Linked List.
    """

    # Function to insert a new node before the given node
    def insertBeforeX(self, head, X, val):
        if head is None:
            return None

        # Insert at the beginning if
        # the value matches the head's data
        if head.data == X:
            return ListNode(val, head)

        temp = head
        while temp.next is not None:
            # Insert at the current position if
            # the next node has the desired value
            if temp.next.data == X:
                newNode = ListNode(val, temp.next)
                temp.next = newNode
                break
            temp = temp.next

        return head

# TC: O(N).
# SC: O(1).
