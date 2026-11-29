"""
Find the starting point in LL

Given the head of a singly linked list, the task is to find the starting point
of a loop in the linked list if it exists. Return the starting node if a loop
exists; otherwise, return null.

A loop exists in a linked list if some node in the list can be reached again by
continuously following the next pointer. Internally, pos denotes the index
(0-based) of the node from where the loop starts.

Note that pos is not passed as a parameter.

Example 1:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, pos = 1
    Output (value of the returned node is displayed): 2
    Explanation: The tail of the linked list connects to the node at 1st index.

Example 2:
    Input: head -> 1 -> 3 -> 7 -> 4, pos = -1
    Output (value of the returned node is displayed): null
    Explanation: No loop is present in the linked list.

Constraints:
    0 <= number of nodes in the cycle <= 10^5
    0 <= ListNode.val <= 10^4
    pos is -1 or a valid index in the linked list

Worked example:
    1. In 4 -> 8 -> 2 -> 6 -> 8, slow and fast first meet at 6.
    2. Reset one to 4, then advance both once. They meet at 8, the cycle entry.

Source:
https://takeuforward.org/practice/dsa/find-the-starting-point-in-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Hash visited nodes and return the first repeat.
# Pattern: The first revisited node is the entry of the cycle.


class SolutionBrute:
    """
    Steps:
    - Walk forward recording node references.
    - Return the first repeated node, or None if traversal ends.

    Related: Detect a loop in LL.
    """

    def findStartingPoint(self, head):
        # Use temp to traverse the linked list
        temp = head

        # Dictionary to store all visited nodes
        visited = {}

        # Traverse the list using temp
        while temp is not None:
            # Check if temp has been encountered again
            if temp in visited:
                # A loop is detected hence return temp
                return temp
            # Store temp as visited
            visited[temp] = True
            # Move to the next node
            temp = temp.next

        # If no loop is detected, return None
        return None


# =====================================================
# Optimal:
# Approach: Floyd detection followed by an equal-speed walk.
# Pattern: From the meeting point and head, equal steps reach the cycle entry.


class Solution:
    """
    Steps:
    - Find a slow-fast meeting or return None.
    - Reset one pointer to the head and advance both one step until they meet.

    Related: Detect a loop in LL.
    """

    def findStartingPoint(self, head):
        # Initialize a slow and fast
        # pointers to the head of the list
        slow = head
        fast = head

        # Phase 1: Detect the loop
        while fast is not None and fast.next is not None:

            # Move slow one step
            slow = slow.next

            # Move fast two steps
            fast = fast.next.next

            # If slow and fast meet,
            # a loop is detected
            if slow == fast:

                # Reset the slow pointer
                # to the head of the list
                slow = head

                # Phase 2: Find the first node of the loop
                while slow != fast:

                    # Move slow and fast one step
                    # at a time
                    slow = slow.next
                    fast = fast.next

                    # When slow and fast meet again,
                    # it's the first node of the loop
                return slow

        # If no loop is found, return None
        return None
