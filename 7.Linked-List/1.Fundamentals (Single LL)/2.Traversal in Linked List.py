"""
Traversal in Linked List

Given the head of a singly Linked List. Traverse the entire Linked List and
return its elements in an array in the order of their appearance.

Example 1:
    Input: linkedList = [5, 4, 3, 1, 0]
    Output: [5, 4, 3, 1, 0]
    Explanation:
        The nodes in the Linked List are 5 -> 4 -> 3 -> 1 -> 0, with the head
        pointing to node with value 5.

Example 2:
    Input: linkedList = [1]
    Output: [1]
    Explanation:
        Only one node (head) present in the list.

Constraints:
    0 <= number of nodes in the Linked List <= 10^5
    0 <= ListNode.val <= 10^4

Worked example:
    1. Start at 4 -> 8 -> 2. Visit 4, then follow its next link to 8.
    2. Visit 8 and 2 in turn. The next link after 2 is empty, so return [4, 8,
       2].

Source:
https://takeuforward.org/practice/dsa/traversal-in-linked-list
"""


class ListNode:
    def __init__(self, x=0, next=None):
        self.data = x
        self.next = next


# =====================================================
# Solution:
# Approach: Linear traversal.
# Pattern: To read every value, follow next pointers from the head.


class Solution:
    """
    Steps:
    - Start at the head with an empty output list.
    - Append each node's value and follow its next pointer.

    Related: Find the length of the Linked List.
    """

    # Function for Linked List Traversal
    def LLTraversal(self, head: ListNode) -> list:
        # Storing a copy
        #Of the linked list
        temp = head
        #To store
        #Values sequentially
        ans = []

        #Keep traversing
        #Until the None
        #Is not encountered
        while temp is not None:
            #Storing of the values
            ans.append(temp.data)
            #Storing the address
            #Of the next node
            temp = temp.next

        #Returning the answer
        return ans

# TC: O(N).
# SC: O(1).
