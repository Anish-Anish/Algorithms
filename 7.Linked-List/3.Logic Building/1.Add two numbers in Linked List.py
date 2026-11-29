"""
Add two numbers in Linked List

Given two non-empty linked lists linkedList1 and linkedList2 which represent two
non-negative integers.

The digits are stored in reverse order with each node storing one digit.

Add two numbers and return the sum as a linked list.

The sum Linked List will be in reverse order as well.

The Two given Linked Lists represent numbers without any leading zeros, except
when the number is zero itself.

Example 1:
    Input: linkedList1 = [5, 4], linkedList2 = [4]
    Output: [9, 4]
    Explanation: linkedList1 = 45, linkedList2 = 4.
        linkedList1 + linkedList2 = 45 + 4 = 49.
        The sum is 49 and when prepare the linked list we reverse the number [9,
        4]

Example 2:
    Input: linkedList1 = [4, 5, 6], linkedList2 = [1, 2, 3]
    Output: [5, 7, 9]
    Explanation: linkedList1 = 654, linkedList2 = 321.
        linkedList1 + linkedList2 = 654 + 321 = 975.
        The sum is 975 and when prepare the linked list we reverse the number
        [5, 7, 9]The sum

Constraints:
    1 <= Number of nodes in each Linked List <= 100
    0 <= value of each node in both Linked List <= 9
    It is guaranteed that the list represents a number that does not have
        leading zeros.

Worked example:
    1. The lists 9 -> 9 and 1 store 99 and 1 with the units digit first.
    2. Add 9 + 1: write 0 and carry 1. Repeat at the second 9, then append the
       last carry to get 0 -> 0 -> 1.

Source:
https://takeuforward.org/practice/dsa/add-two-numbers-in-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Solution:
# Approach: Simultaneous traversal with digit carry.
# Pattern: Least-significant-first lists support digit addition from the head.


class Solution:
    """
    Steps:
    - Add the current digits and carry, using zero for a missing digit.
    - Append the remainder modulo 10 and carry the quotient to the next step.

    Related: Add one to a number represented by LL.
    """

    # Function to add two numbers as linked list
    def addTwoNumbers(self, l1, l2):
        # Dummy node to act as the
        # starting point of the result list
        dummy = ListNode()
        # Temp pointer to build
        # the result list
        temp = dummy
        # Initialize carry
        carry = 0

        # Iterate while there are nodes in l1 or l2,
        # or there's a carry to process
        while l1 or l2 or carry:
            sum = 0

            # Add the value from l1
            # if available
            if l1:
                sum += l1.val
                l1 = l1.next

            # Add the value from l2
            # if available
            if l2:
                sum += l2.val
                l2 = l2.next

            # Add the carry
            sum += carry
            # Update the carry
            carry = sum // 10

            # Create a new node with the digit value
            # and attach it to the result list
            node = ListNode(sum % 10)
            temp.next = node
            # Move to the
            # next position in the result list
            temp = temp.next

        # Return the result list
        # skipping the dummy node
        return dummy.next

# TC: O(max(M, N)).
# SC: O(max(M,N)).
