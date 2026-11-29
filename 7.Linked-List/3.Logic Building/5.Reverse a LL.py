"""
Reverse a LL

Given the head of a singly linked list. Reverse the given linked list and return
the head of the modified list.

Example 1:
    Input: head = [1, 2, 3, 4, 5]
    Output: [5, 4, 3, 2, 1]
    Explanation: The linked list is reversed by changing the direction of each
        link between consecutive nodes, resulting in the list [5, 4, 3, 2, 1].

Example 2:
    Input: head = [6, 8]
    Output: [8, 6]
    Explanation: The link between the two nodes is reversed, changing the list
        from 6->8 to 8->6.

Constraints:
    0 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 10^4

Worked example:
    1. In 4 -> 8 -> 2, make 8 point back to 4 and 2 point back to 8.
    2. Make 4's next link empty. The new head is 2, so the result is 2 -> 8 ->
       4.

Source:
https://takeuforward.org/practice/dsa/reverse-a-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Iterative:
# Approach: Previous, current, and saved next pointers.
# Pattern: Save next before redirecting it to keep the rest of the list.


class Solution:
    """
    Steps:
    - Save the current node's successor and reverse its link.
    - Move forward using the saved successor and return the final previous node.

    Related: Reverse a Doubly Linked List.
    """

    # Function to reverse a linked list
    # Using the 3-pointer approach
    def reverseList(self, head: ListNode) -> ListNode:
        # Initialize 'temp' at
        # head of linked list
        temp = head

        # Initialize pointer 'prev' to NULL,
        # representing the previous node
        prev = None

        # Traverse the list, continue till
        # 'temp' reaches the end (NULL)
        while temp:
            # Store the next node in
            # 'front' to preserve the reference
            front = temp.next

            # Reverse the direction of the
            # current node's 'next' pointer
            # to point to 'prev
            temp.next = prev

            # Move 'prev' to the current
            # node for the next iteration
            prev = temp

            # Move 'temp' to the 'front' node
            # advancing the traversal
            temp = front

        # Return the new head of
        # the reversed linked list
        return prev

# TC: O(N).
# SC: O(1).


# =====================================================
# Recursive:
# Approach: Reverse the suffix and attach the current node after it.
# Pattern: The original successor is the tail of the reversed suffix.


class SolutionRecursive:
    """
    Steps:
    - Recurse until the empty or single-node base case.
    - Point the old successor back to the current node and clear its old next.

    Related: Reverse a Doubly Linked List.
    """

    # Function to reverse a singly linked list using recursion
    def reverseList(self, head: ListNode) -> ListNode:
        # Base case:
        # If the linked list is empty or has only one node,
        # return the head as it is already reversed.
        if not head or not head.next:
            return head

        # Recursive step:
        # Reverse the linked list starting
        # from the second node (head.next).
        newHead = self.reverseList(head.next)

        # Save a reference to the node following
        # the current 'head' node.
        front = head.next

        # Make the 'front' node point
        # to the current
        # 'head' node in the
        # reversed order.
        front.next = head

        # Break the link from
        # the current 'head' node
        # to the 'front' node
        # to avoid cycles.
        head.next = None

        # Return the 'newHead,'
        # which is the new
        # head of the reversed
        # linked list.
        return newHead

# TC: O(N).
# SC: O(N).
