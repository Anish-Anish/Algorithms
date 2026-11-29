"""
Length of loop in LL

Given the head of a singly linked list, find the length of the loop in the
linked list if it exists. Return the length of the loop if it exists; otherwise,
return 0.

A loop exists in a linked list if some node in the list can be reached again by
continuously following the next pointer. Internally, pos is used to denote the
index (0-based) of the node from where the loop starts.

Note that pos is not passed as a parameter.

Example 1:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, pos = 1
    Output: 4
    Explanation: 2 -> 3 -> 4 -> 5 - >2, length of loop = 4.

Example 2:
    Input: head -> 1 -> 3 -> 7 -> 4, pos = -1
    Output: 0
    Explanation: No loop is present in the linked list.

Constraints:
    0 <= number of nodes in the cycle <= 10^5
    0 <= ListNode.val <= 10^4
    pos is -1 or a valid index in the linked list

Worked example:
    1. In 4 -> 8 -> 2 -> 6 -> 8, start at a meeting node inside the cycle.
    2. From 6, follow 6 -> 8 -> 2 -> 6. The lap has three links.

Source:
https://takeuforward.org/practice/dsa/length-of-loop-in-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Hash nodes with their first visit index.
# Pattern: The difference between two visits to one node is the cycle length.


class SolutionBrute:
    """
    Steps:
    - Record each node's first visit index.
    - On a repeat subtract the stored index from the current index.

    Related: Find the starting point in LL.
    """

    def findLengthOfLoop(self, head):
        # Dictionary to store visited nodes and their timer values
        visited_nodes = {}

        # Initialize pointer to traverse the linked list
        temp = head

        # Initialize timer
        # to track visited nodes
        timer = 0

        # Traverse the linked list
        # till temp reaches None
        while temp is not None:
            # If revisiting a node return difference of timer values
            if temp in visited_nodes:
                # Calculate the length of the loop
                loop_length = timer - visited_nodes[temp]

                # Return length of loop
                return loop_length
            # Store the current node
            # and its timer value in
            # the dictionary
            visited_nodes[temp] = timer

            # Move to the next node
            temp = temp.next

            # Increment the timer
            timer += 1

        # If traversal is completed
        # and we reach the end
        # of the list (None)
        # means there is no loop
        return 0

# TC: O(N).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Floyd detection followed by counting a complete lap.
# Pattern: Once inside the cycle, one lap gives its length in constant space.


class Solution:
    """
    Steps:
    - Find a meeting inside the loop with slow and fast pointers.
    - Hold one pointer still and count steps until the other returns.

    Related: Find the starting point in LL.
    """

    # Function to find the length of the loop
    def findLength(self, slow, fast):
        # Count to keep track of nodes encountered in loop
        cnt = 1

        # Move fast by one step
        fast = fast.next

        # Traverse fast till it reaches back to slow
        while slow != fast:
            # At each node
            # increase count by 1
            # move fast forward
            # by one step
            cnt += 1
            fast = fast.next

        # Loop terminates
        # when fast reaches slow again
        # and the count is returned
        return cnt

    # Function to find the length of the loop
    def findLengthOfLoop(self, head):
        slow = head
        fast = head

        # Traverse the list to detect a loop
        while fast is not None and fast.next is not None:
            # Move slow one step
            slow = slow.next
            # Move fast two steps
            fast = fast.next.next

            # If the slow and fast pointers meet
            # there is a loop
            if slow == fast:
                # return the number of nodes
                return self.findLength(slow, fast)

        # If the fast pointer
        # reaches the end,
        # there is no loop
        return 0
