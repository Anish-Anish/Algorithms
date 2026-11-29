"""
Remove duplicates from sorted DLL

Given the head of a doubly linked list with its values sorted in non-decreasing
order. Remove all duplicate occurrences of any value in the list so that only
distinct values are present in the list.

Return the head of the modified linked list.

Example 1:
    Input: head -> 1 <-> 1 <-> 3 <-> 3 <-> 4 <-> 5
    Output: head -> 1 <-> 3 <-> 4 <-> 5
    Explanation: head -> 1 <-> 1 <-> 3 <-> 3 <-> 4 <-> 5
        The underlined nodes were deleted to get the desired result.

Example 2:
    Input: head -> 1 <-> 1 <-> 1 <-> 1 <-> 1 <-> 2
    Output: head -> 1 <-> 2
    Explanation: head -> 1 <-> 1 <-> 1 <-> 1 <-> 1 <-> 2
        The underlined nodes were deleted to get the desired result.

Constraints:
    1 <= number of nodes in the linked list <= 10^5
    -10^4 <= ListNode.val <= 10^4
    Values of nodes are sorted in non-decreasing order.

Worked example:
    1. In 4 <-> 4 <-> 8 <-> 8 <-> 9, retain the first 4 and skip the second.
    2. Repeat for 8 and repair the backward links to get 4 <-> 8 <-> 9.

Source:
https://takeuforward.org/practice/dsa/remove-duplicated-from-sorted-dll
"""


class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev


# =====================================================
# Solution:
# Approach: Skip equal neighbors in a sorted doubly linked list.
# Pattern: Sorted data places every duplicate value in one contiguous run.


class Solution:
    """
    Steps:
    - Keep the first node of each run and find the next different node.
    - Link those nodes in both directions, then advance.

    Related: Delete all occurrences of a key in DLL.
    """

    # To remove duplicates from a sorted doubly linked list
    def removeDuplicates(self, head):
        temp = head

        # Traverse the list
        while temp is not None and temp.next is not None:
            nextNode = temp.next

            # Remove all duplicate nodes
            while nextNode is not None and nextNode.val == temp.val:
                # Store the duplicate node
                duplicate = nextNode
                # Move to the next node
                nextNode = nextNode.next
                # Delete the duplicate node
                del duplicate

            # Link the current node to the next non-duplicate node
            temp.next = nextNode
            # Update previous pointer of next non-duplicate node
            if nextNode is not None:
                nextNode.prev = temp

            # Move to the next node
            temp = temp.next

        return head

# TC: O(n).
# SC: O(1).
