"""
Merge two Sorted Lists

Given the heads of two linked lists, list1 and list2, where each linked list has
its elements sorted in non-decreasing order, merge them into a single sorted
linked list and return the head of the merged linked list.

Example 1:
    Input: list1 = head -> 2 -> 4 -> 7 -> 9, list2 = head -> 1 -> 2 -> 5 -> 6
    Output: head -> 1 -> 2 -> 2 -> 4 -> 5 -> 6 ->7 -> 9
    Explanation: head -> 1 -> 2 -> 2 -> 4 -> 5 -> 6 ->7 -> 9, the underlined
        nodes come from list2, the others come from list1.

Example 2:
    Input: list1 = head -> 1 -> 2 -> 3 -> 4, list2 = head -> 5 -> 6 -> 10
    Output: head -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 10
    Explanation: head -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 10, the underlined nodes
        come from list2, the others come from list1.

Constraints:
    0 <= number of nodes in list1, list2 <= 5 * 10^4
    -10^4 <= ListNode.val <= 10^4
    list1 and list2 are sorted in non-decreasing order.

Worked example:
    1. Merge 1 -> 4 with 2 -> 3. Take 1 first, then 2 and 3 from the other list.
    2. Append the remaining 4. The result is 1 -> 2 -> 3 -> 4.

Source:
https://takeuforward.org/practice/dsa/merge-sorted-lists-
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Collect values, sort them, and build a fresh chain.
# Pattern: An array allows value sorting without tracking input nodes.


class SolutionBrute:
    """
    Steps:
    - Collect values from both lists and sort the array.
    - Append a new node per value to the output list.

    Related: Sort LL.
    """

    # Function to merge two sorted linked lists
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        arr = []
        temp1 = list1
        temp2 = list2


        # Add elements from list1 to the vector
        while temp1:
            arr.append(temp1.val)
            # Move to the next node in list1
            temp1 = temp1.next

        # Add elements from list2 to the vector
        while temp2:
            arr.append(temp2.val)
            # Move to the next node in list2
            temp2 = temp2.next

        # Sorting the vector in ascending order
        arr.sort()

        # Sorted vector to linked list
        dummyNode = ListNode(-1)
        temp = dummyNode
        for val in arr:
            temp.next = ListNode(val)
            temp = temp.next

        # Return the head of
        # merged sorted linked list
        return dummyNode.next

# TC: O(N1 + N2).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Two pointers and a dummy output head.
# Pattern: Sorted inputs let you take the smaller current node each time.


class Solution:
    """
    Steps:
    - Append the smaller current node and advance its source pointer.
    - Attach the remaining chain once one input is exhausted.

    Related: Sort LL.
    """

    # Function to merge two sorted linked lists
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        # Create a dummy node to serve as
        # the head of the merged list
        dummyNode = ListNode(-1)
        temp = dummyNode

        # Traverse both lists simultaneously
        while list1 is not None and list2 is not None:
            # Compare elements of both lists
            # and link the smaller node
            # to the merged list
            if list1.val <= list2.val:
                temp.next = list1
                list1 = list1.next
            else:
                temp.next = list2
                list2 = list2.next
            # Move the temporary pointer
            # to the next node
            temp = temp.next

        # If any list still
        # has remaining elements,
        # append them to the merged list
        if list1 is not None:
            temp.next = list1
        else:
            temp.next = list2

        # Return merged list
        return dummyNode.next

# TC: O(N1 + N2).
# SC: O(1).
