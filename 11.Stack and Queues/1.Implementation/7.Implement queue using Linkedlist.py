"""
Implement queue using Linkedlist

Implement a First-In-First-Out (FIFO) queue using a singly linked list. The
implemented queue should support the following operations: push, pop, peek, and
isEmpty.

Implement the LinkedListQueue class:

void push(int x): Adds element x to the end of the queue.

int pop(): Removes and returns the front element of the queue.

int peek(): Returns the front element of the queue without removing it.

boolean isEmpty(): Returns true if the queue is empty, false otherwise.

Example 1:
    Input:
        ["LinkedListQueue", "push", "push", "peek", "pop", "isEmpty"]
        [[], [3], [7], [], [], []]
    Output: [null, null, null, 3, 3, false]
    Explanation:
        LinkedListQueue queue = new LinkedListQueue();
        queue.push(3);
        queue.push(7);
        queue.peek(); // returns 3
        queue.pop(); // returns 3
        queue.isEmpty(); // returns false

Example 2:
    Input:
        ["LinkedListQueue", "push", "pop", "isEmpty"]
        [[], [2], [], []]
    Output: [null, null, 2, true]
    Explanation:
        LinkedListQueue queue = new LinkedListQueue();
        queue.push(2);
        queue.pop(); // returns 2
        queue.isEmpty(); // returns true

Constraints:
    1 <= numbers of calls made <= 100
    1 <= x <= 100

Worked example:
    1. Push 4 into an empty queue, then link a new node 7 after the rear.
    2. Peek returns 4, and pop removes 4 and promotes 7 to the front.
    3. Another peek returns 7.

Source:
https://takeuforward.org/practice/dsa/implement-queue-using-linkedlist
"""

class Node:
    def __init__(self, d):
        self.val = d
        self.next = None

# =====================================================
# Solution:
# Approach: Maintain front and rear pointers in a singly linked list.
# Pattern: Separate end pointers support constant-time FIFO pushes and pops.


class LinkedListQueue:
    """
    Steps:
    - Append after the rear and remove from the front.
    - When the last node is removed, clear both pointers.

    Related: Implement Queue using Arrays.
    """

    def __init__(self):
        self.start = self.end = None  # Start and End of the queue
        self.size = 0  # Size of the queue

    # Method to push an element in the queue
    def push(self, x):
        # Creating a node
        element = Node(x)

        # If it is the first element being pushed
        if self.start is None:
            # Initialize the pointers
            self.start = self.end = element
        else:
            self.end.next = element  # Updating the pointers
            self.end = element  # Updating the end

        # Increment size by 1
        self.size += 1

    # Method to pop an element from the queue
    def pop(self):
        # If the queue is empty
        if self.start is None:
            return -1  # Pop operation cannot be performed

        value = self.start.val  # Get the front value
        temp = self.start  # Store the front temporarily
        self.start = self.start.next  # Update front to next node
        del temp  # Delete old front node
        self.size -= 1  # Decrement size

        if self.start is None:
            self.end = None

        return value  # Return data

    # Method to get the front element in the queue
    def peek(self):
        # If the queue is empty
        if self.start is None:
            return -1  # Front element cannot be accessed

        return self.start.val  # Return the front

    # Method to check if the queue is empty
    def isEmpty(self):
        return self.size == 0

# TC: O(1).
# SC: O(N).
