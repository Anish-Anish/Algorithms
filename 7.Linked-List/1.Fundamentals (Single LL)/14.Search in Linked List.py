"""
Search in Linked List

You are given the head of a singly linked list and an integer key.

Return true if the key exists in the linked list, otherwise return false.

Example 1:
    Input: head = [1, 2, 3, 4], key = 3
    Output: true
    Explanation: The linked list is 1 -> 2 -> 3 -> 4. The key 3 is present in
        the list.

Example 2:
    Input: head = [7, 8, 9, 10, 11], key = 5
    Output: false
    Explanation: The key 5 is not present in the list.

Constraints:
    The number of nodes in the linked list is in the range 1 <= n <= 10⁵.
    The value of each node is in the range 1 <= Node.val <= 10⁵.
    1 <= key <= 10⁵

Worked example:
    1. For 4 -> 8 -> 2 and key 8, compare 4 first, then follow its next link.
    2. The second value matches. Return true.

Source:
https://takeuforward.org/practice/dsa/search-in-linked-list
"""


class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None


# =====================================================
# Solution:
# Approach: Linear search with early exit.
# Pattern: Without sorted order or indexing, inspect nodes from the head.


class Solution:
    """
    Steps:
    - Compare each visited value with the key.
    - Return true on a match or false after reaching the end.

    Related: Traversal in Linked List.
    """

    # Function to search a key in linked list
    def searchKey(self, head: ListNode, key: int) -> bool:
        # Traverse through the linked list
        while head is not None:
            # If current node's value equals key, return True
            if head.val == key:
                return True
            # Move to the next node
            head = head.next
        # If key not found, return False
        return False

# TC: O(n).
# SC: O(1).
