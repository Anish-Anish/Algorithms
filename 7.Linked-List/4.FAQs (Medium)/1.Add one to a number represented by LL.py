"""
Add one to a number represented by LL

Given the head of a singly linked list representing a positive integer number.
Each node of the linked list represents a digit of the number, with the 1st node
containing the leftmost digit of the number and so on. The task is to add one to
the value represented by the linked list and return the head of a linked list
containing the final value.

The number will contain no leading zeroes except when the value represented is
zero itself.

Example 1:
    Input: head -> 1 -> 2 -> 3
    Output: head -> 1 -> 2 -> 4
    Explanation: The number represented by the linked list = 123.
        123 + 1 = 124.

Example 2:
    Input: head -> 9 -> 9
    Output: head -> 1 -> 0 -> 0
    Explanation: The number represented by the linked list = 99.
        99 + 1 = 100.

Constraints:
    0 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 9
    No leading zeroes in the value represented.

Worked example:
    1. The list 9 -> 9 stores 99 with the most significant digit first.
    2. From the right, each 9 plus carry becomes 0. Prepend the remaining carry
       to get 1 -> 0 -> 0.

Source:
https://takeuforward.org/practice/dsa/add-one-to-a-number-represented-by-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Iterative:
# Approach: Reverse the list, propagate carry, and reverse again.
# Pattern: Reverse the list to start at the least-significant digit.


class SolutionIterative:
    """
    Steps:
    - Reverse the list and add one, moving through any trailing nines.
    - Reverse back and add a new leading node if carry remains.

    Related: Add two numbers in Linked List.
    """

    # Function to reverse the linked list
    def reverseList(self, head: ListNode) -> ListNode:
        # Initialize pointers
        prev = None
        current = head
        next = None

        while current is not None:
            # Store next node
            next = current.next
            # Reverse the link
            current.next = prev
            # Move prev to current
            prev = current
            # Move current to next
            current = next

        return prev

    # Function to add one to Linked List
    def addOne(self, head: ListNode) -> ListNode:
        # Reverse the linked list
        head = self.reverseList(head)

        # Create a dummy node
        current = head
        # Initialize carry with 1
        carry = 1

        while current is not None:
            # Sum the current node's value and the carry
            sum = current.val + carry
            # Update carry
            carry = sum // 10
            # Update the node's value
            current.val = sum % 10

            # If no carry left, break the loop
            if carry == 0:
                break

            # If we've reached the end of the list and there's still a carry,
            # add a new node with the carry value
            if current.next is None and carry != 0:
                current.next = ListNode(carry)
                break

            # Move to the next node
            current = current.next

        # Reverse the list
        head = self.reverseList(head)

        # New head
        return head

# TC: O(N).
# SC: O(1).


# =====================================================
# Recursive:
# Approach: Carry propagation on the return from recursion.
# Pattern: Recursion reaches the least-significant digit and then moves left.


class Solution:
    """
    Steps:
    - Recurse past the tail with an initial carry of one.
    - Update each digit while returning and prepend a node if carry remains.

    Related: Add two numbers in Linked List.
    """

    # Helper function to add one to the linked list
    def addHelper(self, temp: ListNode) -> int:
        # If the list is empty
        # return a carry of 1
        if temp is None:
            return 1

        # Recursively call addHelper
        # For the next node
        carry = self.addHelper(temp.next)

        # Add the carry
        # to the current node's value
        temp.val += carry

        # If the current node's value
        # is less than 10
        # no further carry is needed
        if temp.val < 10:
            return 0

        # If the current node's value is 10 or more
        # set it to 0 and return a carry of 1
        temp.val = 0
        return 1

    def addOne(self, head: ListNode) -> ListNode:
        # Call the helper function
        # to start the addition process
        carry = self.addHelper(head)

        # If there is a carry left
        # after processing all nodes
        # add a new node at the head
        if carry == 1:
            newNode = ListNode(1)
            # Link the new node to the current head
            newNode.next = head
            # Update the head to the new node
            head = newNode
        # Return the head
        return head

# TC: O(N).
# SC: O(N).
