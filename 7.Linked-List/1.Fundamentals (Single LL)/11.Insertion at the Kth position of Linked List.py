"""
Insertion at the Kth position of Linked List

Given the head of a singly linked list and two integers X and K, insert a node
with value X as the k^th node of the linked list and return the head of the
modified list.

Example 1:
    Input: linkedList = [1, 2, 3], X = 5, K = 2
    Output: [1, 5, 2, 3]

Example 2:
    Input: linkedList = [], X = 7, K = 1
    Output: [7]
    Explanation:
        Note that the value of the head was changed.

Constraints:
    n == number of nodes in the Linked List
    0 <= n <= 1000
    0 <= ListNode.val <= 100
    0 <= X <= 100
    1 <= K <= n+1

Worked example:
    1. For 4 -> 8 -> 2, insert 6 at K = 2, just after 4.
    2. Link 6 to the old successor 8, then link 4 to 6: 4 -> 6 -> 8 -> 2.

Source:
https://takeuforward.org/practice/dsa/insertion-at-the-kth-position-of-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Position counter and insertion after the predecessor.
# Pattern: Insert at K by finding the node at K - 1 first.


class Solution:
    """
    Steps:
    - Handle an empty list or insertion at the first position.
    - At the predecessor, preserve the old next link on the new node and attach
      it.

    Related: Insertion before the value X in Linked List.
    """

    # Function to insert a new node at the kth position
    def insertAtKthPosition(self, head, X, K):
        # If the linked list is empty
        # and k is 1, insert the
        # new node as the head
        if head is None:
            if K == 1:
                return ListNode(X)
            else:
                return head

        # If K is 1, insert the new
        # node at the beginning
        # of the linked list
        if K == 1:
            return ListNode(X, head)

        cnt = 0
        temp = head

        # Traverse the linked list
        # to find the node at position k-1
        while temp is not None:
            cnt += 1
            if cnt == K - 1:
                # Insert the new node after the node
                # at position k-1
                newNode = ListNode(X, temp.next)
                temp.next = newNode
                break
            temp = temp.next

        return head

# TC: O(N).
# SC: O(1).
