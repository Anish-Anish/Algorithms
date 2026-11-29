"""
Clone a LL with random and next pointer

Given the head of a special linked list of n nodes where each node contains an
additional pointer called 'random' which can point to any node in the list or
null.

Construct a deep copy of the linked list where,

n new nodes are created with corresponding values as original linked list.

The random pointers point to the corresponding new nodes as per their
arrangement in the original list.

Return the head of the newly constructed linked list.

Note: For custom input, a n x 2 matrix is taken with each row having 2 values:[
val, random_index] where,

val: an integer representing ListNode.val

random_index: index of the node (0 - n-1) that the random pointer points to,
otherwise -1.

Example 1:
    Input: [[1, -1], [2, 0], [3, 4], [4, 1], [5, 2]]
    Output: 1 2 3 4 5, true
    Explanation: All the nodes in the new list have same corresponding values as
        original nodes.
        All the random pointers point to their corresponding nodes in the new
        list.
        'true' represents that the nodes and references were created new.

Example 2:
    Input: [[5, -1], [3, -1], [2, 1], [1, 1]]
    Output: 5 3 2 1, true
    Explanation: All the nodes in the new list have same corresponding values as
        original nodes.
        All the random pointers point to their corresponding nodes in the new
        list.
        'true' represents that the nodes and references were created new.
        [[5, -1], [3, -1], [2, -1], [1, -1]] will be incorrect, although it has
        the same values.

Constraints:
    n == number of nodes in the linked list.
    1 <= n <= 10^5
    -10^4 <= ListNode.val <= 10^4
    0 <= random_index < n or random_index == -1.

Worked example:
    1. Use 4 -> 8 with the random link from 4 to 8 and from 8 back to 4.
    2. Create clones 4' and 8'. Set 4'.next and 4'.random to 8', and 8'.random
       to 4'.

Source:
https://takeuforward.org/practice/dsa/clone-a-ll-with-random-and-next-pointer
"""


class ListNode:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


# =====================================================
# Brute:
# Approach: Hash map from original nodes to clones.
# Pattern: A node map lets you resolve random links after every clone exists.


class SolutionBrute:
    """
    Steps:
    - Allocate one clone per original and record the mapping.
    - Use the mapping to assign each clone's next and random links.

    Related: Find the intersection point of Y LL.
    """

    # Function to clone linked list with random pointers
    def copyRandomList(self, head):
        # If the head is null, return null
        if not head:
            return None

        # Create a dictionary to map original nodes to their corresponding
        # copied nodes
        mpp = {}
        temp = head

        # Create copies of each node
        while temp:
            # Create new node with same value as original
            newNode = ListNode(temp.val)
            # Map to original node
            mpp[temp] = newNode
            # Move to next node
            temp = temp.next

        # Reset temp
        temp = head

        # Connect the next and random pointers of the copied nodes using the map
        while temp:
            # Get copied node from the map
            copyNode = mpp[temp]
            # Set next pointer of copied node to the copied node of the next
            # original node
            copyNode.next = mpp.get(temp.next)
            # Set the random pointer of the copied node to the copied node of
            # the random original node
            copyNode.random = mpp.get(temp.random)
            temp = temp.next

        # Return the head
        return mpp[head]

# TC: O(2N).
# SC: O(N).


# =====================================================
# Optimal:
# Approach: Interleave copies, set random links, and separate the chains.
# Pattern: An adjacent clone makes every original-to-copy lookup local.


class Solution:
    """
    Steps:
    - Insert each clone after its original and resolve its random link.
    - Detach the cloned chain and restore the original next links.

    Related: Find the intersection point of Y LL.
    """

    # Insert a copy of each node in between the original nodes
    def insertCopyInBetween(self, head):
        temp = head
        while temp:
            nextElement = temp.next
            # Create a new node with the same data
            copy = ListNode(temp.val)

            copy.next = nextElement

            temp.next = copy

            temp = nextElement

    # Function to connect random pointers of the copied nodes
    def connectRandomPointers(self, head):
        temp = head
        while temp:
            # Access the copied node
            copyNode = temp.next

            # If the original node has a random pointer
            # point the copied node's random to the
            # corresponding copied random node
            # set the copied node's random to null
            # if the original random is null
            if temp.random:
                copyNode.random = temp.random.next
            else:
                copyNode.random = None

            # Move to next original node
            temp = temp.next.next

    # Function to retrieve the deep copy of the linked list
    def getDeepCopyList(self, head):
        temp = head
        # Create a dummy node
        dummyNode = ListNode(-1)
        # Initialize a result pointer
        res = dummyNode

        while temp:
            # Creating a new List by
            # pointing to copied nodes
            res.next = temp.next
            res = res.next

            # Disconnect and revert back
            # to the initial state of the
            # original linked list
            temp.next = temp.next.next
            temp = temp.next

        # Return the deep copy
        # of the list starting
        # from the dummy node
        return dummyNode.next

    # Function to clone the linked list
    def copyRandomList(self, head):
        # If the original list is empty, return null
        if not head:
            return None

        # Insert nodes in between
        self.insertCopyInBetween(head)
        # Connect random pointers
        self.connectRandomPointers(head)
        # Retrieve deep copy of linked list
        return self.getDeepCopyList(head)

# TC: O(3N).
# SC: O(N).
