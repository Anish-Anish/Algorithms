"""
Remove Nth node from the back of the LL

Given the head of a singly linked list and an integer n. Remove the n^th node
from the back of the linked List and return the head of the modified list. The
value of n will always be less than or equal to the number of nodes in the
linked list.

Example 1:
    Input: linkedList = 1 -> 2 -> 3 -> 4 -> 5, n = 2
    Output: 1 -> 2 -> 3 -> 5
    Explanation: The 2nd node from the back was the node with value 4.

Example 2:
    Input: linkedList = 5 -> 4 -> 3 -> 2 -> 1, n = 5
    Output: 4 -> 3 -> 2 -> 1
    Explanation: The 5th node from the back is the first node.

Constraints:
    1 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 10^4
    1 <= n <= number of nodes in the Linked List.

Worked example:
    1. For 4 -> 8 -> 2 -> 6 and N = 2, the second node from the tail is 2.
    2. Its predecessor is 8. Link 8 directly to 6 to remove 2.

Source:
https://takeuforward.org/practice/dsa/remove-nth-node-from-the-back-of-the-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Count nodes and convert the position from the end.
# Pattern: Length turns an offset from the tail into an index from the head.


class SolutionBrute:
    """
    Steps:
    - Count the list length and handle deletion of the head if N equals it.
    - Find the predecessor of the target and bypass the node.

    Related: Deletion of the Kth element of Linked List.
    """

    # Function to remove the nth node from end
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        if not head:
            return None
        cnt = 0
        temp = head

        # Count the number of nodes
        while temp:
            cnt += 1
            temp = temp.next

        # If N equals the total number of nodes, delete the head
        if cnt == n:
            return head.next

        # Calculate the position of the node to delete (res)
        res = cnt - n
        temp = head

        # Traverse to the node just before the one to delete
        while res > 1:
            res -= 1
            temp = temp.next

        # Delete the Nth node from the end
        temp.next = temp.next.next
        return head

# TC: O(L).
# SC: O(1).


# =====================================================
# Optimal:
# Approach: Two pointers separated by N links.
# Pattern: A fixed gap positions the trailing pointer relative to the tail.


class Solution:
    """
    Steps:
    - Advance the fast pointer by N steps.
    - Move both pointers until the slow pointer can bypass the target.

    Related: Deletion of the Kth element of Linked List.
    """

    # Function to remove the nth node from end
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # Creating pointers
        fastp = head
        slowp = head

        # Move the fastp pointer N nodes ahead
        for _ in range(n):
            fastp = fastp.next

        # If fastp becomes NULL the Nth node from the end is the head
        if not fastp:
            return head.next

        # Move both pointers Until fastp reaches the end
        while fastp.next:
            fastp = fastp.next
            slowp = slowp.next

        # Delete the Nth node from the end
        slowp.next = slowp.next.next
        return head

# TC: O(N).
# SC: O(1).
