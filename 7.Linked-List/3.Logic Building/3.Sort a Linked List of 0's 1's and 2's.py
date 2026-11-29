"""
Sort a Linked List of 0's 1's and 2's

Given the head of a singly linked list consisting of only 0, 1 or 2.

Sort the given linked list and return the head of the modified list.

Do it in-place by changing the links between the nodes without creating new
nodes.

Example 1:
    Input: linkedList = [1, 0, 2, 0 , 1]
    Output: [0, 0, 1, 1, 2]
    Explanation: The values after sorting are [0, 0, 1, 1, 2].

Example 2:
    Input: linkedList = [1, 1, 1, 0]
    Output: [0, 1, 1, 1]
    Explanation: The values after sorting are [0, 1, 1, 1].

Constraints:
    0 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 2

Worked example:
    1. Start with 2 -> 0 -> 1 -> 2 -> 0. There are two zeros, one one, and two
       twos.
    2. Write back those counts or join the three chains in order: 0 -> 0 -> 1 ->
       2 -> 2.

Source:
https://takeuforward.org/practice/dsa/sort-a-ll-of-0's-1's-and-2's
"""


class ListNode:
    def __init__(self, x=0, next=None):
        self.data = x
        self.next = next


# =====================================================
# Brute:
# Approach: Count each of the three values and overwrite in order.
# Pattern: A fixed, small value range fits in a constant-size frequency count.


class SolutionBrute:
    """
    Steps:
    - Count the zeros, ones, and twos in the first pass.
    - Write those values back in ascending order in the second pass.

    Related: Segregate odd and even nodes in Linked List.
    """

    # Function to sort the linked list
    def sortList(self, head):
        # Initialize counts
        c0 = 0
        c1 = 0
        c2 = 0
        temp = head

        # Count the number of 0s,
        # 1s, and 2s
        while temp is not None:
            if temp.data == 0:
                c0 += 1
            elif temp.data == 1:
                c1 += 1
            elif temp.data == 2:
                c2 += 1
            temp = temp.next

        temp = head

        # Reassign values to the
        # nodes based on the counts
        while temp is not None:
            if c0 > 0:
                temp.data = 0
                c0 -= 1
            elif c1 > 0:
                temp.data = 1
                c1 -= 1
            elif c2 > 0:
                temp.data = 2
                c2 -= 1
            temp = temp.next

        return head

# TC: O(2N).
# SC: O(1).


# =====================================================
# Optimal:
# Approach: Partition into three chains using dummy heads.
# Pattern: Separate chains reorder nodes while preserving their values.


class Solution:
    """
    Steps:
    - Append each node to its value's chain.
    - Join the zero, one, and two chains and terminate the final tail.

    Related: Segregate odd and even nodes in Linked List.
    """

    # Function to sort the linked list
    def sortList(self, head):
        # If the list is empty or has only one
        # node, return as it is already sorted
        if head is None or head.next is None:
            return head

        # Dummy nodes to point to heads of
        # three lists
        zeroHead = ListNode(-1)
        oneHead = ListNode(-1)
        twoHead = ListNode(-1)

        # Pointers to current last nodes of
        # three lists
        zero = zeroHead
        one = oneHead
        two = twoHead
        temp = head

        # Traverse the original list
        # and distribute the nodes
        # into three lists
        while temp is not None:
            if temp.data == 0:
                zero.next = temp
                zero = temp
            elif temp.data == 1:
                one.next = temp
                one = temp
            elif temp.data == 2:
                two.next = temp
                two = temp
            temp = temp.next

        # Connect the three lists together
        zero.next = oneHead.next if oneHead.next else twoHead.next
        one.next = twoHead.next
        two.next = None

        # New head of the sorted list
        newHead = zeroHead.next

        # Return the new head
        return newHead

# TC: O(N).
# SC: O(1).
