"""
Find the intersection point of Y LL

Given the heads of two linked lists A and B, containing positive integers. Find
the node at which the two linked lists intersect. If they do intersect, return
the node at which the intersection begins, otherwise return null.

The Linked List will not contain any cycles. The linked lists must retain their
original structure, given as per the input, after the function returns.

Note: for custom input, the following parameters are required(your program is
not provided with these parameters):

intersectVal - The value of the node where the intersection occurs. This is -1
if there is no intersected node.

skipA - The number of nodes to skip ahead in listA (starting from the head) to
get to the intersected node(-1 if no intersection).

skipB - The number of nodes to skip ahead in listB (starting from the head) to
get to the intersected node(-1 if no intersection).

listA - The first linked list.

listB - The second linked list.

Example 1:
    Input: listA: intersectVal = 4, skipA = 3, skipB = 2, head -> 1 -> 2 -> 3 ->
        4 -> 5, listB: head -> 7 -> 8 -> 4 -> 5
    Output (value at returned node is displayed): 4
    Explanation: The two lists have nodes with values 4 and 5 as their tails.

Example 2:
    Input: listA: intersectVal = -1, skipA = -1, skipB = -1, head -> 1 -> 2 ->
        3, listB: head -> 8 -> 9
    Output (value at returned node is displayed): null
    Explanation: The two lists do not intersect.

Constraints:
    m == number of nodes in listA.
    n == number of nodes in listB.
    1 <= m, n <= 5 * 10^4
    0 <= ListNode.val <= 10^4
    0 <= skipA < m
    0 <= skipB < n
    intersectVal, skipA, skipB is -1 if listA and listB do not intersect.
    intersectVal == listA[skipA] == listB[skipB] if listA and listB intersect.

Worked example:
    1. Let A be 4 -> 8 -> 2 -> 6 and B be 9 -> 2 -> 6, with the same nodes 2 and
       6.
    2. After aligning remaining distances, both pointers first meet at the
       shared 2.

Source:
https://takeuforward.org/practice/dsa/find-the-intersection-point-of-y-ll
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# =====================================================
# Brute:
# Approach: Hash set of node references.
# Pattern: An intersection shares node identity, even if values repeat.


class SolutionBrute:
    """
    Steps:
    - Store the node references from the first list.
    - Return the first node from the second list that is in the set.

    Related: Find the starting point in LL.
    """

    # Function to find the intersection node of two linked lists
    def getIntersectionNode(self, headA, headB):
        # Create a hash set to store the nodes
        # Of the first list
        nodes_set = set()

        # Traverse the first linked list
        # And add all its nodes to the set
        while headA is not None:
            nodes_set.add(headA)
            headA = headA.next

        # Traverse the second linked list
        # And check for intersection
        while headB is not None:
            # If a node from the second list is found in the set,
            # It means there is an intersection
            if headB in nodes_set:
                return headB
            headB = headB.next

        # No intersection found, return None
        return None

# TC: O(N + M).
# SC: O(N).


# =====================================================
# Better:
# Approach: Measure both lengths and align the pointers.
# Pattern: Equal remaining distances make the shared tail line up.


class SolutionBetter:
    """
    Steps:
    - Count both lengths and advance the longer list's pointer by the gap.
    - Move both pointers together until they match.

    Related: Find the starting point in LL.
    """

    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        temp1 = headA
        temp2 = headB
        n1, n2 = 0, 0

        # Get the length of first linked list
        while temp1:
            n1 += 1
            temp1 = temp1.next

        # Get the length of second linked list
        while temp2:
            n2 += 1
            temp2 = temp2.next

        # Traverse the longer list and bring the pointers to same level
        if n1 < n2:
            return self.collisionPoint(headA, headB, n2 - n1)

        return self.collisionPoint(headB, headA, n1 - n2)

    def collisionPoint(self, smallerListHead, longerListHead, lengthDiff):
        temp1, temp2 = smallerListHead, longerListHead

        # Adjust the pointers to same level
        for _ in range(lengthDiff):
            temp2 = temp2.next

        while temp1 != temp2:
            temp1 = temp1.next
            temp2 = temp2.next

        return temp1

# TC: O(N + M).
# SC: O(1).


# =====================================================
# Optimal:
# Approach: Two pointers switch lists at the end.
# Pattern: Switching lists cancels the difference between prefix lengths.


class Solution:
    """
    Steps:
    - Walk both lists, sending each pointer to the other head at the end.
    - Stop when the pointers match at the shared node or both are empty.

    Related: Find the starting point in LL.
    """

    # Function to find the intersection node of two linked lists
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # Edge case
        if headA is None or headB is None:
            return None

        # Initialize two pointers to traverse the lists
        d1, d2 = headA, headB

        # Traverse both lists until the pointers meet
        while d1 != d2:
            # Move both the pointers by one place
            d1 = d1.next
            d2 = d2.next

            # If intersection is found
            if d1 == d2:
                return d1

            # If either of the two pointers reaches end, place at the front of
            # next linked list
            if d1 is None:
                d1 = headB
            if d2 is None:
                d2 = headA

        # Return the intersection node
        return d1

# TC: O(N + M).
# SC: O(1).
