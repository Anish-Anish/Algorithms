"""
Flattening of LL

Given a special linked list containing n head nodes where every node in the
linked list contains two pointers:

‘Next’ points to the next node in the list

‘Child’ pointer to a linked list where the current node is the head

Each of these child linked lists is in sorted order and connected by a 'child'
pointer.

Flatten this linked list such that all nodes appear in a single sorted layer
connected by the 'child' pointer and return the head of the modified list.

Example 1:
    Input (child chains in next-link order):
        [3], [2, 10], [1, 7, 11, 12], [4, 9], [5, 6, 8]
    Output: head -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 11 -> 12
    Explanation: All the linked lists are joined together and sorted in a single
        level through the child pointer.

Example 2:
    Input (child chains in next-link order):
        [4, 10], [2, 5, 20], [12, 13, 16, 17]
    Output: head -> 2 -> 4 -> 5 -> 10 -> 12 -> 13 -> 16 -> 17 -> 20
    Explanation: All the linked lists are joined together and sorted in a single
        level through the child pointer.

Constraints:
    n == Number of head nodes
    1 <= n <= 100
    1 <= Number of nodes in each child linked list <= 100
    0 <= ListNode.val <= 1000
    All child linked lists are sorted in non-decreasing order

Worked example:
    1. Use child chains 1 -> 5 and 2 -> 3 with top-level next linking 1 to 2.
    2. For the heap variant, take 1 and expose 5, then take 2 and expose 3.
    3. Take 3 and then 5 to obtain the sorted child chain 1 -> 2 -> 3 -> 5.

Source:
https://takeuforward.org/practice/dsa/flattening-of-ll
"""


import heapq


class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None
        self.child = None


# =====================================================
# Brute:
# Approach: Collect all values, sort, and build a child-linked chain.
# Pattern: Collect-and-sort works when you can allocate a fresh output chain.


class ListNodeBrute:
    def __init__(self, val=0, next=None, child=None):
        self.val = val
        self.next = next
        self.child = child


class SolutionBrute:
    """
    Steps:
    - Visit each top-level head and its child chain, collecting values.
    - Sort and build a single list linked through child.

    Related: Merge two Sorted Lists.
    """

    # Function to convert a vector to a linked list
    def convertArrToLinkedList(self, arr):
        # Create a dummy node to serve as
        # the head of the linked list
        dummyNode = ListNodeBrute(-1)
        temp = dummyNode

        # Iterate through the vector and
        # create nodes with vector elements
        for i in range(len(arr)):
            # Create a new node with the vector element
            temp.child = ListNodeBrute(arr[i])

            # Update the temporary pointer
            temp = temp.child

        # Return the linked list starting
        # from the next of the dummy node
        return dummyNode.child

    # Function to flatten a linked list with child pointers
    def flattenLinkedList(self, head):
        arr = []

        # Traverse through the linked list
        while head is not None:
            # Traverse through the child
            # nodes of each head node
            t2 = head

            while t2 is not None:
                # Store each node's data in the array
                arr.append(t2.val)

                # Move to the next child node
                t2 = t2.child

            # Move to the next head node
            head = head.next

        # Sort the array containing node values
        arr.sort()

        # Convert the sorted array back to a linked list
        return self.convertArrToLinkedList(arr)

# TC: O(NxM).
# SC: O(NxM).


# =====================================================
# Better:
# Approach: Collect all values, sort, and build a child-linked chain.
# Pattern: Collect-and-sort suits a flattening task that permits a fresh chain.


class ListNodeBetter:
    def __init__(self, val=0, next=None, child=None):
        self.val = val
        self.next = next
        self.child = child


class SolutionBetter:
    """
    Steps:
    - Visit each head and its child chain, collecting values.
    - Sort the values and build the flattened chain through child.

    Related: Merge two Sorted Lists.
    """

    # Function to convert a vector to a linked list
    def convertArrToLinkedList(self, arr):
        # Create a dummy node to serve as
        # the head of the linked list
        dummyNode = ListNodeBetter(-1)
        temp = dummyNode

        # Iterate through the vector and
        # create nodes with vector elements
        for i in range(len(arr)):
            # Create a new node with the vector element
            temp.child = ListNodeBetter(arr[i])

            # Update the temporary pointer
            temp = temp.child

        # Return the linked list starting
        # from the next of the dummy node
        return dummyNode.child

    # Function to flatten a linked list with child pointers
    def flattenLinkedList(self, head):
        arr = []

        # Traverse through the linked list
        while head is not None:
            # Traverse through the child
            # nodes of each head node
            t2 = head

            while t2 is not None:
                # Store each node's data in the array
                arr.append(t2.val)

                # Move to the next child node
                t2 = t2.child

            # Move to the next head node
            head = head.next

        # Sort the array containing node values
        arr.sort()

        # Convert the sorted array back to a linked list
        return self.convertArrToLinkedList(arr)

# TC: O(NxM).
# SC: O(NxM).


# =====================================================
# Optimal:
# Approach: Min-heap merge of sorted child chains.
# Pattern: A heap finds the next smallest node across multiple sorted chains.


class Solution:
    """
    Steps:
    - Push each chain head with a tie-breaker, then pop the smallest node.
    - Append it, push its child if present, and clear its next pointer.

    Related: Merge two Sorted Lists.
    """

    def flattenLinkedList(self, head):
        # Min-heap to store the current node of each child list
        heap = []
        counter = 0

        # Insert all head nodes into the min-heap
        temp = head
        while temp:
            heapq.heappush(heap, (temp.val, counter, temp))
            counter += 1
            temp = temp.next

        # Dummy node to build the flattened list
        dummy = ListNode(-1)
        tail = dummy

        while heap:
            # Extract the smallest node
            _, _, node = heapq.heappop(heap)

            # Add the node to the flattened list
            tail.child = node
            tail = node

            # Insert the next node from the same child list
            if node.child:
                heapq.heappush(heap, (node.child.val, counter, node.child))
                counter += 1

            # Remove the next pointer
            node.next = None

        # End the flattened list
        tail.child = None

        return dummy.child

# TC: O(N log k).
# SC: O(k).
