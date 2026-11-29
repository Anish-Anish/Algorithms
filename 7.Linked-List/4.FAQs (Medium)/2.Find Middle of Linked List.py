"""
Find Middle of Linked List

Given the head of a singly Linked List, return the middle node of the Linked
List.

If the Linked List has an even number of nodes, return the second middle one.

Example 1:
    Input: head -> 3 -> 8 -> 7 -> 1 -> 3
    Output (value at returned node): 7
    Explanation: There are 5 nodes, so the middle node is the 3^rd Node, with
        value 7.

Example 2:
    Input: head -> 2 -> 9 -> 1 -> 4 -> 0 -> 4
    Output (value at returned node): 4
    Explanation: There are 6 nodes, thus both the 3^rd and 4^th nodes are
        middle. So the 2^nd middle node (4^th Node) is returned with value 4.

Constraints:
    1 <= number of Nodes in the Linked List <= 10^5
    -10^4 <= ListNode.val <= 10^4

Worked example:
    1. In 4 -> 8 -> 2 -> 6, the two central nodes are 8 and 2.
    2. The second middle is returned. With fast and slow pointers, slow reaches
       2 as fast runs out of nodes.

Source:
https://takeuforward.org/practice/dsa/find-middle-of-linked-list
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Count nodes, then walk to the middle index.
# Pattern: The second middle is at zero-based index length // 2.


class SolutionBrute:
    """
    Steps:
    - Count the nodes first.
    - Advance from the head by half the length and return that node.

    Related: Delete the middle node in LL.
    """

    # Function to get the middle node of linked list
    def middleOfLinkedList(self, head):
        temp = head
        count = 0

        # Traverse the linked list
        while temp is not None:
            count += 1  # Increment the count by one
            temp = temp.next

        mid_position = (count) // 2 + 1

        middle_node = head
        for _ in range(1, mid_position):
            middle_node = middle_node.next

        return middle_node

# TC: O(N).
# SC: O(1).


# =====================================================
# Optimal:
# Approach: Slow and fast pointers.
# Pattern: A pointer moving at half speed reaches the middle when fast ends.


class Solution:
    """
    Steps:
    - Move slow one step and fast two steps per iteration.
    - Return slow when fast cannot advance again.

    Related: Delete the middle node in LL.
    """

    # Function to get the middle node of linked list
    def middleOfLinkedList(self, head):
        slow = head
        fast = head

        # Until the fast pointer reaches None or the last node
        while fast is not None and fast.next is not None:
            # Move slow pointer by one step
            slow = slow.next

            # Move fast pointer by two steps
            fast = fast.next.next

        return slow

# TC: O(N/2).
# SC: O(1).
