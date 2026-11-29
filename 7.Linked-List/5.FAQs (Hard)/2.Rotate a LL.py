"""
Rotate a LL

Given the head of a singly linked list containing integers, shift the elements
of the linked list to the right by k places and return the head of the modified
list. Do not change the values of the nodes, only change the links between
nodes.

Example 1:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, k = 2
    Output: head -> 4 -> 5 -> 1 -> 2 -> 3
    Explanation:
        List after 1 shift to right: head -> 5 -> 1 -> 2 -> 3 -> 4.
        List after 2 shift to right: head -> 4 -> 5 -> 1 -> 2 -> 3.

Example 2:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, k = 4
    Output: head -> 2 -> 3 -> 4 -> 5 -> 1
    Explanation:
        List after 1 shift to right: head -> 5 -> 1 -> 2 -> 3 -> 4.
        List after 2 shift to right: head -> 4 -> 5 -> 1 -> 2 -> 3.
        List after 3 shift to right: head -> 3 -> 4 -> 5 -> 1 -> 2.
        List after 4 shift to right: head -> 2 -> 3 -> 4 -> 5 -> 1.

Constraints:
    0 <= number of nodes in the linked list <= 10^5
    -10^4 <= ListNode.val <= 10^4
    0 <= k <= 5 * 10^5
    k may have values greater than number of nodes in the linked list.

Worked example:
    1. For 4 -> 8 -> 2 -> 6 and K = 2, close the ring by linking 6 to 4.
    2. Cut after 8 so its old successor 2 is the new head: 2 -> 6 -> 4 -> 8.

Source:
https://takeuforward.org/practice/dsa/rotate-a-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Repeat moving the tail to the front.
# Pattern: A single right rotation is one tail removal followed by a prepend.


class SolutionBrute:
    """
    Steps:
    - Scan to the penultimate node and detach the tail.
    - Point the tail to the old head and repeat K times.

    Related: Reverse LL in group of given size K.
    """

    # Function to rotate the list by k steps
    def rotateRight(self, head: ListNode, k: int) -> ListNode:
        # Base case: if list is empty or has only one node
        if not head or not head.next:
            return head

        # Perform rotation k times
        for _ in range(k):
            temp = head
            # Find the second last node
            while temp.next.next:
                temp = temp.next
            # Get the last node
            end = temp.next
            # Break the link between
            # second last and last node
            temp.next = None
            # Make the last node
            # as new head
            end.next = head
            head = end

        return head

# TC: O(NxK).
# SC: O(1).


# =====================================================
# Optimal:
# Approach: Close the list into a ring, then cut at the new tail.
# Pattern: Modulo length removes full turns before choosing the cut point.


class Solution:
    """
    Steps:
    - Find the length and connect the tail to the head.
    - Walk to the new tail and break the ring after it.

    Related: Reverse LL in group of given size K.
    """

    # Function to rotate the list by k steps
    def rotateRight(self, head: ListNode, k: int) -> ListNode:
        if not head or not head.next or k == 0:
            return head

        # Calculating length
        temp = head
        length = 1
        while temp.next:
            length += 1
            temp = temp.next

        # Link last node to first node
        temp.next = head
        # When k is more than length of list
        k = k % length
        # To get end of the list
        end = length - k
        while end > 0:
            temp = temp.next
            end -= 1

        # Breaking last node link and pointing to NULL
        head = temp.next
        temp.next = None

        return head

# TC: O(N).
# SC: O(1).
