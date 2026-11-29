"""
Sort LL

Given the head of a singly linked list. Sort the values of the linked list in
non-decreasing order and return the head of the modified linked list.

Example 1:
    Input: head -> 5 -> 6 -> 1 -> 2 -> 1
    Output: head -> 1 -> 1 -> 2 -> 5 -> 6
    Explanation: 1 <= 1 <= 2 <= 5 <= 6

Example 2:
    Input: head -> 6 -> 5 -> -1 -> -2 -> -3
    Output: head -> -3 -> -2 -> -1 -> 5 -> 6
    Explanation: -3 <= -2 <= -1 <= 5 <= 6

Constraints:
    0 <= number of nodes in the linked list <= 1000
    -10^4 <= ListNode.val <= 10^4

Worked example:
    1. Split 4 -> 1 -> 3 -> 2 into 4 -> 1 and 3 -> 2.
    2. Sort the halves to 1 -> 4 and 2 -> 3, then merge into 1 -> 2 -> 3 -> 4.

Source:
https://takeuforward.org/practice/dsa/sort-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Sort an array of values and write them back.
# Pattern: An auxiliary array offers sorting without changing any links.


class SolutionBrute:
    """
    Steps:
    - Copy each node value to an array and sort it.
    - Traverse the original nodes and assign the sorted values in order.

    Related: Merge two Sorted Lists.
    """

    # Function to sort Linked List
    def sortList(self, head):
        # List to store node values
        arr = []

        # Temporary pointer to traverse
        # the linked list
        temp = head

        # Traverse the linked list
        while temp:
            arr.append(temp.val)
            temp = temp.next

        # Sort list containing node values
        arr.sort()

        # Reassign sorted values to
        # linked list nodes
        temp = head
        for val in arr:
            # Update the node's data
            temp.val = val
            # Move to the next node
            temp = temp.next

        # Return the head
        return head

# TC: O(N).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Linked list merge sort.
# Pattern: A linked list can be split and merged by rewiring pointers.


class Solution:
    """
    Steps:
    - Find the midpoint and cut the list into two halves.
    - Sort each half recursively and merge the two sorted chains.

    Related: Merge two Sorted Lists.
    """

    # Function to merge two sorted linked lists
    def mergeTwoSortedLinkedLists(self, list1, list2):
        # Create dummy node to serve as head of merged list
        dummyNode = ListNode(-1)
        temp = dummyNode

        # Traverse both lists simultaneously
        while list1 is not None and list2 is not None:
            # Compare elements of both lists and link the smaller node to the
            # merged list
            if list1.val <= list2.val:
                temp.next = list1
                list1 = list1.next
            else:
                temp.next = list2
                list2 = list2.next
            # Move the temporary pointer to the next node
            temp = temp.next

        # If any list still has remaining elements, append them to the merged
        # list
        if list1 is not None:
            temp.next = list1
        else:
            temp.next = list2

        # Return the merged list starting from the next of the dummy node
        return dummyNode.next

    # Function to find the middle of a linked list
    def findMiddle(self, head):
        # If the list is empty or has only one node, the middle is the head
        # itself
        if head is None or head.next is None:
            return head

        # Initializing slow and fast pointers
        slow = head
        fast = head.next

        # Move the fast pointer twice as fast as the slow pointer
        # When the fast pointer reaches the end, the slow pointer will be at the
        # middle
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        return slow

    # Function to perform merge sort on a linked list
    def sortList(self, head):
        # Base case: if the list is empty or has only one node, it is already
        # sorted, so return the head
        if head is None or head.next is None:
            return head

        # Find middle of list using findMiddle function
        middle = self.findMiddle(head)

        # Divide the list into two halves
        right = middle.next
        middle.next = None
        left = head

        # Recursively sort left and right halves
        left = self.sortList(left)
        right = self.sortList(right)

        # Merge the sorted halves using the mergeTwoSortedLinkedLists function
        return self.mergeTwoSortedLinkedLists(left, right)

# TC: O(N log N).
# SC: O(1).
