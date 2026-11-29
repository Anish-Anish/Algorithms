"""
Deletion of the Kth element of Linked List

Given the head of a singly linked list and an integer k, delete the k^th node of
the linked list and return the head of the modified list.

Example 1:
    Input: linkedList = [3, 4, 5], k = 2
    Output: linkedList = [3, 5]
    Explanation:
        The 2^nd node with value 4 was removed.

Example 2:
    Input: linkedList = [1, 2, 3], k = 1
    Output: [2, 3]
    Explanation:
        The 1^st Node was removed, note that the value of the head has changed.

Constraints:
    n == number of nodes in the Linked list
    1 <= n <= 1000
    0 <= ListNode.val <= 100
    1 <= k <= n

Worked example:
    1. For 4 -> 8 -> 2 and K = 2, the predecessor of 8 is 4.
    2. Link 4 directly to 2. The head is unchanged and the list is 4 -> 2.

Source:
https://takeuforward.org/practice/dsa/deletion-of-the-kth-element-of-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Position counter and predecessor pointer.
# Pattern: Delete an interior node by joining its predecessor and successor.


class Solution:
    """
    Steps:
    - Handle an empty list and the first position separately.
    - Walk to the requested position and bypass the node.

    Related: Delete the element with value X.
    """

    # Function to delete the k-th node of a linked list
    def deleteKthNode(self, head, k):
        # If the list is empty, return None
        if head is None:
            return None

        # If k is 1, delete the head node
        if k == 1:
            head = head.next
            return head

        # Initialize a temporary pointer
        temp = head

        # Traverse to the (k-1)th node
        for i in range(k - 2):
            if temp is None:
                break
            temp = temp.next

        # If k is greater than the number of nodes,
        # return the unchanged list
        if temp is None or temp.next is None:
            return head

        # Delete the k-th node
        temp.next = temp.next.next

        # Return head
        return head

# TC: O(N).
# SC: O(1).
