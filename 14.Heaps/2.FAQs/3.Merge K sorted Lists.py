"""
Merge K sorted Lists

Given heads of k sorted linked lists as an array called heads, merge them into
one single sorted linked list and return the head of that list.

Example 1:
    Input: heads = [[head -> 1 -> 2 -> 3 -> 4], [head -> -4 -> -3], [head -> -5
        -> -3 -> 1 -> 2 -> 3 -> 4]]
    Output: head -> -5 -> -4 -> -3 -> -3 -> 1 -> 1 -> 2 -> 2 -> 3 -> 3 -> 4 -> 4
    Explanation:
        head -> -5 -> -4 -> -3 -> -3 -> 1 -> 1 -> 2 -> 2 -> 3 -> 3 -> 4 -> 4
        The nodes in bold come from the 3rd list, the underlined nodes come from
        the 2nd list, rest are from the 1st list.

Example 2:
    Input: heads = [[head -> -5 -> -4 -> -1], [head -> 10 -> 11 -> 12]]
    Output: head -> -5 -> -4 -> -1 -> 10 -> 11 -> 12
    Explanation:
        head -> -5 -> -4 -> -1 -> 10 -> 11 -> 12
        The nodes in bold come from the 1st list, rest are from the 2nd list.

Constraints:
    2 <= k <= 100
    1 <= number of nodes in each list <= 100
    -1000 <= values of each node <= 1000
    All lists are sorted in non-decreasing order.

Worked example:
    1. Merge 1 -> 4 with 2 -> 3.
    2. Take 1, then 2 and 3, then the remaining 4.

Source:
https://takeuforward.org/practice/dsa/merge-k-sorted-lists
"""

import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# =====================================================
# Divide & Conquer:
# Approach: Merge one candidate from each sorted list.
# Pattern: The next output is the smallest unconsumed head among the lists.


class SolutionDivideConquer:
    """
    Steps:
    - Start with an array of k sorted linked list heads.
    - At each round, merge pairs of lists (0 with 1, 2 with 3, etc.).
    - Each merge is a standard two-pointer operation for sorted lists.

    Related: Sort a K-Sorted Array.
    """

    # Function to merge two sorted lists
    def merge_two(self, a, b):
        dummy = ListNode(0)
        tail = dummy
        while a and b:
            if a.val <= b.val:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next
        tail.next = a or b
        return dummy.next

    # Function to merge k sorted lists
    def mergeKSortedLists(self, heads):
        if not heads:
            return None
        n = len(heads)
        step = 1
        while step < n:
            for i in range(0, n - step, step * 2):
                heads[i] = self.merge_two(heads[i], heads[i + step])
            step *= 2
        return heads[0]

# =====================================================
# Min Heap:
# Approach: Merge one candidate from each sorted list.
# Pattern: The next output is the smallest unconsumed head among the lists.


class Solution:
    """
    Steps:
    - Push all non-null list heads into a Min Heap, keyed by their node values.
    - Pop the smallest node and append it to the result list.
    - If the popped node has a next node, push it into the heap.

    Related: Sort a K-Sorted Array.
    """

    # Function to merge k sorted linked lists using Min Heap
    def mergeKSortedLists(self, heads):
        # Initialize empty heap
        heap = []
        # Counter for unique identification
        count = 0

        # Push all non-null heads into heap
        for node in heads:
            if node:
                heapq.heappush(heap, (node.val, count, node))
                count += 1

        # Dummy node for merged list
        dummy = ListNode(0)
        tail = dummy

        # Process until heap is empty
        while heap:
            # Pop smallest node
            _, _, smallest = heapq.heappop(heap)
            # Attach to result list
            tail.next = smallest
            tail = tail.next

            # Push its next node if available
            if smallest.next:
                heapq.heappush(heap, (smallest.next.val, count, smallest.next))
                count += 1

        # Return merged list head
        return dummy.next
