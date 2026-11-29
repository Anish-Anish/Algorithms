"""
Insert node before (kth node) in Doubly Linked List

Given the head of a doubly linked list and two integers X and K, insert a new
node with value X, before the K^th node of the linked list and return the head
of the modified linked list.

Example 1:
    Input: head = [1, 3, 5], X = 7, K = 2
    Output: head = [1, 7, 3, 5]
    Explanation: A node with value 7 was added before the 2nd node.

Example 2:
    Input: head = [5], X = 7, K = 1
    Output: head = [7, 5]
    Explanation: A node with value 7 was added, note that the head was changed.

Constraints:
    n == Number of nodes in the linked list
    1 <= n <= 100
    0 <= ListNode.val <= 100
    0 <= X <= 100
    1 <= K <= n

Worked example:
    1. In 4 <-> 8 <-> 2, insert 6 before position K = 2, which is 8.
    2. Link 4 and 6, then 6 and 8, in both directions.

Source:
https://takeuforward.org/practice/dsa/insert-node-before-kth-node-in-dll
"""


class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


# =====================================================
# Solution:
# Approach: Find the Kth node and splice before it.
# Pattern: When K is 1, insertion replaces the head pointer.


class Solution:
    """
    Steps:
    - Handle the first position separately.
    - Reach the target and update next and prev links around the new node.

    Related: Insert before given node in Doubly Linked List.
    """

    # Function to insert a node before the
    # Kth node in a doubly linked list
    def insertBeforeKthPosition(self, head, X, K):
        # If node has to be inserted before the head
        if K == 1:
            newHead = ListNode(X, None, head)
            head.prev = newHead
            return newHead

        # Temporary pointer
        temp = head

        # Reach Kth node
        count = 0
        while temp is not None:
            count += 1

            # If Kth node is reached, Break out of the loop
            if count == K:
                break

            # Otherwise Keep moving temp forward
            temp = temp.next

        # Track the node
        prev = temp.prev

        # Create new node with data as X
        newNode = ListNode(X, prev, temp)

        # Join new node
        prev.next = newNode
        temp.prev = newNode

        # Return head
        return head

# TC: O(N).
# SC: O(1).
