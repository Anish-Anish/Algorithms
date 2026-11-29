"""
Delete the element with value X

Given the head of a singly linked list and an integer X, delete the node with
value X and return the head of the modified list.

Example 1:
    Input: linkedList = [3, 4, 5], X = 5
    Output: [3, 4]
    Explanation:
        The node with value 5 was removed.

Example 2:
    Input: linkedList = [3, 4, 5], X = 7
    Output: [3, 4, 5]
    Explanation:
        No nodes were removed.

Constraints:
    n == number of nodes in the Linked list
    1 <= n <= 1000
    0 <= ListNode.val <= 100
    0 <= X <= 100
    Number of nodes with value X is either 0 or 1

Worked example:
    1. For 4 -> 8 -> 2 and X = 8, find the first 8 and its predecessor, 4.
    2. Point 4 to the successor of 8. The result is 4 -> 2.

Source:
https://takeuforward.org/practice/dsa/delete-the-element-with-value-x
"""


class ListNode:
    def __init__(self, x=0, next=None):
        self.data = x
        self.next = next


# =====================================================
# Solution:
# Approach: Search by value and bypass the match.
# Pattern: For the first occurrence, stop as soon as a node matches.


class Solution:
    """
    Steps:
    - Handle a match at the head first.
    - Track the preceding node while scanning and bypass the first match.

    Related: Deletion of the Kth element of Linked List.
    """

    # To delete a node with a specific value in a linked list
    def deleteNodeWithValueX(self, head, X):
        # Check if list is empty
        if head is None:
            return head

        # If first node has target value, delete
        if head.data == X:
            head = head.next
            return head

        temp = head
        prev = None

        # Traverse the list to find
        # the node with the target value
        while temp is not None:
            if temp.data == X:
                # Adjust the pointers
                prev.next = temp.next
                return head
            prev = temp
            temp = temp.next

        return head

# TC: O(N).
# SC: O(1).
