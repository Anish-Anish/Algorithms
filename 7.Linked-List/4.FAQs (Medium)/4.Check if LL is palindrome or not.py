"""
Check if LL is palindrome or not

Given the head of a singly linked list representing a positive integer number.
Each node of the linked list represents a digit of the number, with the 1st node
containing the leftmost digit of the number and so on. Check whether the linked
list values form a palindrome or not. Return true if it forms a palindrome,
otherwise, return false.

A palindrome is a sequence that reads the same forward and backwards.

Example 1:
    Input: head -> 3 -> 7 -> 5 -> 7 -> 3
    Output: true
    Explanation: 37573 is a palindrome.

Example 2:
    Input: head -> 1 -> 1 -> 2 -> 1
    Output: false
    Explanation: 1121 is not a palindrome.

Constraints:
    1 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 9
    The number represented does not contain any leading zeroes.

Worked example:
    1. For 4 -> 8 -> 2 -> 8 -> 4, the outer values match, then the two 8s match.
    2. A stack gives 4 and 8 in reverse order. With pointer reversal, the
       reversed suffix also reads 4 -> 8 and is restored after comparison.

Source:
https://takeuforward.org/practice/dsa/check-if-ll-is-palindrome-or-not
"""


class ListNode:
    def __init__(self, data1=0, next1=None):
        self.val = data1
        self.next = next1


# =====================================================
# Brute:
# Approach: Stack of node values and a second forward traversal.
# Pattern: A stack reads stored values in reverse order.


class ListNodeBrute:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class SolutionBrute:
    """
    Steps:
    - Push each value during the first pass.
    - Walk from the head again and compare each value with a stack pop.

    Related: Reverse a LL.
    """

    def isPalindrome(self, head):
        # Create an empty stack
        stack = []

        # Initialize temporary pointer
        temp = head

        # Traverse the linked list
        while temp is not None:
            # Push the data from
            # the current node onto the stack
            stack.append(temp.val)

            # Move to the next node
            temp = temp.next

        # Reset temporary pointer
        # back to the head of the
        # linked list
        temp = head

        # Compare values by popping from the
        # stack and checking against linked list nodes
        while temp is not None:
            if temp.val != stack.pop():
                # If values don't match,
                # it's not a palindrome
                return False

            # Move to the next node
            # in the linked list
            temp = temp.next

        # If all values match,
        # it's a palindrome
        return True

# TC: O(2xN).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Find the middle, reverse the second half, and compare.
# Pattern: Two scans can compare mirrored nodes once one half is reversed.


class Solution:
    """
    Steps:
    - Use slow and fast pointers, then reverse the suffix.
    - Compare both halves and restore the original links.

    Related: Reverse a LL.
    """


    # Function to reverse a linked list
    # using the iterative approach
    def reverseLinkedList(self, head):
        # Initialize previous pointer as None
        prev = None

        # Initialize current pointer as head
        curr = head

        # Traverse the list until all nodes are processed
        while curr is not None:
            # Temporarily store the next node
            next_node = curr.next

            # Reverse the link direction
            curr.next = prev

            # Move 'prev' one step forward
            prev = curr

            # Move 'curr' one step forward
            curr = next_node

        # 'prev' now points to the new head after reversal
        return prev

    def isPalindrome(self, head):
        # Check if the linked list is empty
        # or has only one node
        if head is None or head.next is None:
            # It's a palindrome by definition
            return True

        # Initialize two pointers, slow and fast,
        # to find the middle of the linked list
        slow = head
        fast = head

        # Traverse the linked list to find the
        # middle using the slow-fast pointer approach
        while fast.next is not None and fast.next.next is not None:
            # Move slow pointer one step
            slow = slow.next

            # Move fast pointer two steps
            fast = fast.next.next

        # Reverse the second half of the linked list
        # starting from the node after the middle
        newHead = self.reverseLinkedList(slow.next)

        # Pointer to the first half
        first = head

        # Pointer to the reversed second half
        second = newHead

        # Compare nodes from both halves
        # one by one to check for palindrome
        while second is not None:
            # If mismatch found, it's not a palindrome
            if first.val != second.val:
                # Restore the original list before returning
                self.reverseLinkedList(newHead)
                return False

            # Move both pointers one step ahead
            first = first.next
            second = second.next

        # Restore the second half of the linked list
        # to its original order
        self.reverseLinkedList(newHead)

        # All values matched, the list is a palindrome
        return True

# TC: O(2xN).
# SC: O(1).
