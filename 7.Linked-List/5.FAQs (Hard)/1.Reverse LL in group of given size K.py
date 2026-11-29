"""
Reverse LL in group of given size K

Given the head of a singly linked list containing integers, reverse the nodes of
the list in groups of k and return the head of the modified list. If the number
of nodes is not a multiple of k, then the remaining nodes at the end should be
kept as is and not reversed.

Do not change the values of the nodes, only change the links between nodes.

Example 1:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, k = 2
    Output: head -> 2 -> 1 -> 4 -> 3 -> 5
    Explanation: The groups 1 -> 2 and 3 -> 4 were reversed as 2 -> 1 and 4 ->
        3.

Example 2:
    Input: head -> 1 -> 2 -> 3 -> 4 -> 5, k = 3
    Output: head -> 3 -> 2 -> 1 -> 4 -> 5
    Explanation: The groups 1 -> 2 -> 3 were reversed as 3 -> 2 -> 1.
        Note that 4 -> 5 was not reversed.

Constraints:
    1 <= k <= number of nodes in the linked list <= 10^5
    -10^4 <= ListNode.val <= 10^4

Worked example:
    1. For 4 -> 8 -> 2 -> 6 -> 5 and K = 2, reverse 4 -> 8 and 2 -> 6 as
       separate groups.
    2. Reconnect the groups. The final 5 stays in place: 8 -> 4 -> 6 -> 2 -> 5.

Source:
https://takeuforward.org/practice/dsa/reverse-ll-in-group-of-given-size-k
"""


class ListNode:
    def __init__(self, data1=0, next1=None):
        self.val = data1
        self.next = next1


# =====================================================
# Solution:
# Approach: Isolate complete groups of K, reverse each, and reconnect.
# Pattern: Check a group's length before rewiring it to preserve a short suffix.


class Solution:
    """
    Steps:
    - Find the Kth node and save the next group before isolating this one.
    - Reverse the group, reconnect its ends, and continue from the saved link.

    Related: Reverse a LL.
    """

    # Function to reverse a linked list
    # Using the 3-pointer approach
    def reverseLinkedList(self, head):
        # Initialize 'temp' at
        # head of linked list
        temp = head

        # Initialize pointer 'prev'
        # to NULL, representing
        # the previous node
        prev = None

        # Continue till 'temp'
        # reaches the end (NULL)
        while temp is not None:
            # Store the next node in 'front'
            # to preserve the reference
            front = temp.next

            # Reverse the direction of the
            # current node's 'next' pointer
            # to point to 'prev'
            temp.next = prev

            # Move 'prev' to the current
            # node for the next iteration
            prev = temp

            # Move 'temp' to the 'front' node
            # advancing the traversal
            temp = front

        # Return the new head
        # of the reversed linked list
        return prev

    # Function to get the Kth node from a
    # given position in the linked list
    def getKthNode(self, temp, k):
        # Decrement K
        # as we already start
        # from the 1st node
        k -= 1

        # Decrement K until it reaches the desired position
        while temp is not None and k > 0:
            # Decrement k as temp progresses
            k -= 1

            # Move to the next node
            temp = temp.next

        # Return the Kth node
        return temp

    # Function to reverse nodes in groups of K
    def reverseKGroup(self, head, k):
        # Initialize a temporary
        # node to traverse the list
        temp = head

        # Initialize a pointer to track
        # the last node of the previous group
        prevLast = None

        # Traverse through the linked list
        while temp is not None:
            # Get the Kth node of the current group
            kThNode = self.getKthNode(temp, k)

            # If the Kth node is NULL
            # (not a complete group)
            if kThNode is None:
                # If there was a previous group,
                # link the last node to the current node
                if prevLast:
                    prevLast.next = temp

                # Exit the loop
                break

            # Store the next node
            # after the Kth node
            nextNode = kThNode.next

            # Disconnect the Kth node
            # to prepare for reversal
            kThNode.next = None

            # Reverse the nodes from temp to the Kth node
            self.reverseLinkedList(temp)

            # Adjust the head if the reversal
            # starts from the head
            if temp == head:
                head = kThNode
            else:
                # Link the last node of the previous
                # group to the reversed group
                prevLast.next = kThNode

            # Update the pointer to the
            # last node of the previous group
            prevLast = temp

            # Move to the next group
            temp = nextNode

        # Return the head of the modified linked list
        return head

# TC: O(2N).
# SC: O(1).
