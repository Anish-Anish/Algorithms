"""
Implement Queue using Arrays

Implement a First-In-First-Out (FIFO) queue using an array. The implemented
queue should support the following operations: push, peek, pop, and isEmpty.

Implement the ArrayQueue class:

void push(int x): Adds element x to the end of the queue.

int pop(): Removes and returns the front element of the queue.

int peek(): Returns the front element of the queue without removing it.

boolean isEmpty(): Returns true if the queue is empty, false otherwise.

Example 1:
    Input:
        ["ArrayQueue", "push", "push", "peek", "pop", "isEmpty"]
        [[], [5], [10], [], [], []]
    Output: [null, null, null, 5, 5, false]
    Explanation:
        ArrayQueue queue = new ArrayQueue();
        queue.push(5);
        queue.push(10);
        queue.peek(); // returns 5
        queue.pop(); // returns 5
        queue.isEmpty(); // returns false

Example 2:
    Input:
        ["ArrayQueue", "isEmpty"]
        [[]]
    Output: [null, true]
    Explanation:
        ArrayQueue queue = new ArrayQueue();
        queue.isEmpty(); // returns true

Constraints:
    1 <= numbers of calls made <= 100
    1 <= x <= 100

Worked example:
    1. Push 4 and 7, in that order. The front is at the slot containing 4.
    2. Peek and the next pop return 4. The front moves to the slot containing 7.
    3. A subsequent peek returns 7.

Source:
https://takeuforward.org/practice/dsa/implement-queue-using-arrays
"""

# =====================================================
# Solution:
# Approach: Use a circular array with front, rear, and size.
# Pattern: Modulo arithmetic reuses slots freed at the front of the queue.


class ArrayQueue:
    """
    Steps:
    - Place new values at the rear and remove them from the front.
    - Advance both indices modulo capacity. The published capacity is 10 items.

    Related: Implement queue using Linkedlist.
    """

    # Constructor
    def __init__(self):
        # Array to store queue elements
        self.arr = [0] * 10
        # Indices for start and end of the queue
        self.start = -1
        self.end = -1
        # Current size and maximum size of the queue
        self.currSize = 0
        self.maxSize = 10

    # Method to push an element into the queue
    def push(self, x):
        # Check if the queue is full
        if self.currSize == self.maxSize:
            print("Queue is full\nExiting...")
            exit(1)

        # If the queue is empty, initialize start and end
        if self.end == -1:
            self.start = 0
            self.end = 0
        else:
            # Circular increment of end
            self.end = (self.end + 1) % self.maxSize

        self.arr[self.end] = x
        self.currSize += 1

    # Method to pop an element from the queue
    def pop(self):
        # Check if the queue is empty
        if self.start == -1:
            print("Queue Empty\nExiting...")
            exit(1)
        popped = self.arr[self.start]

        # If the queue has only one element, reset start and end
        if self.currSize == 1:
            self.start = -1
            self.end = -1
        else:
            # Circular increment of start
            self.start = (self.start + 1) % self.maxSize

        self.currSize -= 1
        return popped

    # Method to get the front element of the queue
    def peek(self):
        # Check if the queue is empty
        if self.start == -1:
            print("Queue is Empty")
            exit(1)
        return self.arr[self.start]

    # Method to determine whether the queue is empty
    def isEmpty(self):
        return self.currSize == 0

# TC: O(1).
# SC: O(1).
