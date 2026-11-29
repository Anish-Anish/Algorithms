"""
Detect a loop in LL

Given the head of a singly linked list. Return true if a loop exists in the
linked list or return false.

A loop exists in a linked list if some node in the list can be reached again by
continuously following the next pointer.

Internally, pos is used to denote the index(0-based) of the node from where the
loop starts. Note that pos is not passed as a parameter.

Example 1:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, pos = 1
    Output: true
    Explanation: The tail of the linked list connects to the node at 1st index.

Example 2:
    Input: head -> 1 -> 3 -> 7 -> 4, pos = -1
    Output: false
    Explanation: No loop is present in the linked list.

Constraints:
    0 <= number of nodes in the cycle <= 10^5
    0 <= ListNode.val <= 10^4
    pos is -1 or a valid index in the linked list

Worked example:
    1. In 4 -> 8 -> 2 -> 6, connect 6's next back to 8.
    2. A visited-node scan sees 8 again. Fast and slow pointers meet at 6.

Source:
https://takeuforward.org/practice/dsa/detect-a-loop-in-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Hash visited node references during traversal.
# Pattern: Returning to the same node proves a cycle.


class SolutionBrute:
    """
    Steps:
    - Store each visited node while walking forward.
    - Return true on a repeat or false on reaching the end.

    Related: Find the starting point in LL.
    """

    # Function to detect a loop in the linked list
    def hasCycle(self, head):
        # Initialize a pointer 'temp'
        # At the head of the linked list
        temp = head

        # Create a set to keep track of
        # Encountered nodes
        nodeSet = set()

        # Traverse the linked list
        while temp is not None:
            # If the node is already in the
            # Set, there is a loop
            if temp in nodeSet:
                return True
            # Store the current node
            # In the set
            nodeSet.add(temp)

            # Move to the next node
            temp = temp.next

        # If the list is successfully traversed
        # Without a loop, return False
        return False

# TC: O(N).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Floyd's slow and fast pointers.
# Pattern: In a cycle, the faster pointer eventually catches the slower pointer.


class Solution:
    """
    Steps:
    - Move slow one link and fast two links.
    - A meeting means a cycle and reaching the end means there is none.

    Related: Find the starting point in LL.
    """

    # Function to detect a loop in a linked
    # list using the Tortoise and Hare Algorithm
    def hasCycle(self, head):
        # Initialize two pointers, slow and fast,
        # to the head of the linked list
        slow = head
        fast = head

        # Step 2: Traverse the linked list with
        # the slow and fast pointers
        while fast is not None and fast.next is not None:
            # Move slow one step
            slow = slow.next
            # Move fast two steps
            fast = fast.next.next

            # Check if slow and fast pointers meet
            if slow == fast:
                return True  # Loop detected

        # If fast reaches the end of the list,
        # there is no loop
        return False
