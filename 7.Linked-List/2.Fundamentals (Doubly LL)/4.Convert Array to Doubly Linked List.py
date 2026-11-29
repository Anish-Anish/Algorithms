"""
Convert Array to Doubly Linked List

Given an array arr, convert it into a doubly linked list and return the head of
the list.

Example 1:
    Input: arr = [1, 2, 3, 4]
    Output: [1, 2, 3, 4]

Example 2:
    Input: arr = [7, 7]
    Output: [7, 7]

Constraints:
    n == nums.length
    0 <= n <= 100
    0 <= nums[i] <= 100

Worked example:
    1. For [4, 8, 2], create 4 as the head and append 8 after it.
    2. Append 2 after 8. Forward links read 4 -> 8 -> 2 and prev links read 2 ->
       8 -> 4.

Source:
https://takeuforward.org/practice/dsa/convert-array-to-dll
"""


class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


# =====================================================
# Solution:
# Approach: Build a doubly linked list from left to right.
# Pattern: An append must set both the forward and backward links.


class Solution:
    """
    Steps:
    - Create the head from the first array value.
    - For each later value, set the new node's prev and the old tail's next.

    Related: Introduction to Doubly LL.
    """

    # Function to convert an array to a doubly linked list
    def arrayToDoublyLinkedList(self, arr):
        # If array is empty, return None
        if not arr:
            return None

        # Create head node with first element of the array
        head = ListNode(arr[0])
        # Initialize 'prev' to the head node
        prev = head

        for i in range(1, len(arr)):
            # Create a new node
            temp = ListNode(arr[i], prev, None)
            # Update 'next' pointer
            prev.next = temp
            # Move 'prev' to newly created node
            prev = temp

        # Return head
        return head

# TC: O(N).
# SC: O(N).
