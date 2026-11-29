"""
Segregate odd and even nodes in Linked List

Given the head of a singly linked list. Group all the nodes with odd indices
followed by all the nodes with even indices and return the reordered list.

Consider the 1^st node to have index 1 and so on. The relative order of the
elements inside the odd and even group must remain the same as the given input.

Example 1:
    Input: linkedList = [1, 2, 3, 4, 5]
    Output: [1, 3, 5, 2, 4]
    Explanation:
        The nodes with odd indices are 1, 3, 5 and the ones with even indices
        are 2, 4.

Example 2:
    Input: linkedList = [4, 3, 2, 1]
    Output: [4, 2, 3, 1]
    Explanation:
        The nodes with odd indices are 4, 2 and the ones with even indices are
        3, 1.

Constraints:
    0 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 10^4

Worked example:
    1. In 4 -> 8 -> 2 -> 6 -> 5, the odd positions contain 4, 2, and 5.
    2. The even positions contain 8 and 6. Put the two groups together to get 4
       -> 2 -> 5 -> 8 -> 6.

Source:
https://takeuforward.org/practice/dsa/segregate-odd-and-even-nodes-in-ll
"""


class ListNode:
    def __init__(self, x=0, next=None):
        self.data = x
        self.next = next


# =====================================================
# Brute:
# Approach: Two passes to collect values by position, then write them back.
# Pattern: An auxiliary array can reorder values while keeping the links intact.


class SolutionBrute:
    """
    Steps:
    - Collect the odd-position values followed by the even-position values.
    - Traverse again and overwrite node values in that order.

    Related: Sort a Linked List of 0's 1's and 2's.
    """

    # Function to segregate odd and even indices nodes
    def oddEvenList(self, head):
        # Check if list is empty or has only one node
        if not head or not head.next:
            return head

        # To store values
        array = []
        temp = head

        # Traverse the list, skipping one node,
        # and store values in the vector
        while temp and temp.next:
            array.append(temp.data)
            temp = temp.next.next

        # If the traversal ends on a valid
        # odd-indexed node, include its value as well
        if temp:
            array.append(temp.data)

        # Reset temp
        temp = head.next

        # Traverse the list again, skipping one node ,
        # and store values in the vector
        while temp and temp.next:
            array.append(temp.data)
            temp = temp.next.next

        # If the traversal ends on a valid
        # even-indexed node, include its value as well
        if temp:
            array.append(temp.data)

        # Reset temp
        temp = head
        i = 0

        # Update node values
        while temp:
            temp.data = array[i]
            temp = temp.next
            i += 1

        return head

# TC: O(2xN).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Two linked chains for odd and even positions.
# Pattern: Relink nodes in encounter order to keep the partition stable.


class Solution:
    """
    Steps:
    - Advance one pointer along odd positions and one along even positions.
    - Link the odd tail to the saved even head.

    Related: Sort a Linked List of 0's 1's and 2's.
    """

    # Function to rearrange nodes
    def oddEvenList(self, head):
        if not head or not head.next:
            return head

        # Initialize pointers for odd
        # and even nodes and keep
        # track of the first even node
        odd = head
        even = head.next
        firstEven = head.next

        # Rearranging nodes
        while even and even.next:
            odd.next = odd.next.next
            even.next = even.next.next
            odd = odd.next
            even = even.next

        # Connect the last odd
        # node to the first even node
        odd.next = firstEven

        return head

# TC: O(N/2).
# SC: O(1).
