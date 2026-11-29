"""
Find Pairs with Given Sum in Doubly Linked List

Given the head of a sorted doubly linked list of positive distinct integers, and
a target integer, return a 2D array containing all unique pairs of nodes (a, b)
such that a + b == target.

Each pair should be returned as a 2-element array [a, b] with a < b. The list is
sorted in ascending order. If there are no such pairs, return an empty list.

Example 1:
    Input: head = [1, 2, 4, 5, 6, 8, 9], target = 7
    Output: [[1, 6], [2, 5]]
    Explanation:
        1 + 6 = 7 and 2 + 5 = 7 are the valid pairs.

Example 2:
    Input: head = [1, 5, 6], target = 6
    Output: [[1, 5]]
    Explanation:
        1 + 5 = 6 is the only valid pair.

Constraints:
    0 <= number of nodes <= 10^5
    1 <= Node.val <= 10^5
    1 <= target <= 10^5
    The linked list is sorted in strictly increasing order
    The linked list contains distinct values

Worked example:
    1. For 1 <-> 2 <-> 4 <-> 5 and target 6, compare the outer values 1 and 5.
    2. Record [1, 5] and move inward. Then 2 and 4 also sum to 6, yielding [2,
       4].

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Linked-List / FAQS (DLL)
"""


class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None


# =====================================================
# Solution:
# Approach: Two pointers from the head and tail.
# Pattern: With sorted values, advance the left pointer when the sum is low.


class Solution:
    """
    Steps:
    - Find the tail and compare sums from both ends.
    - Move the lower or upper endpoint as needed, stopping at a meeting or
      crossing.

    Related: Remove duplicates from sorted DLL.
    """

    def findPairsWithGivenSum(self, head, target):
        # Handle empty or single-node case
        if not head or not head.next:
            return []

        # Find tail node
        tail = head
        while tail.next:
            tail = tail.next

        # Initialize two pointers
        left, right = head, tail
        result = []

        # Move inward
        while left and right and left != right and left.prev != right:
            total = left.val + right.val

            if total == target:
                result.append([left.val, right.val])
                left = left.next
                right = right.prev
            elif total < target:
                left = left.next
            else:
                right = right.prev

        return result

# TC: O(n).
# SC: O(1).
