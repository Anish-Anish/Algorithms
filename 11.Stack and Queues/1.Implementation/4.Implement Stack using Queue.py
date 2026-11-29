"""
Implement Stack using Queue

Implement a Last-In-First-Out (LIFO) stack using a single queue. The implemented
stack should support the following operations: push, pop, top, and isEmpty.

Implement the QueueStack class:

void push(int x): Pushes element x onto the stack.

int pop(): Removes and returns the top element of the stack.

int top(): Returns the top element of the stack without removing it.

boolean isEmpty(): Returns true if the stack is empty, false otherwise.

Example 1:
    Input:
        ["QueueStack", "push", "push", "pop", "top", "isEmpty"]
        [[], [4], [8], [], [], []]
    Output: [null, null, null, 8, 4, false]
    Explanation:
        QueueStack stack = new QueueStack();
        stack.push(4);
        stack.push(8);
        stack.pop(); // returns 8
        stack.top(); // returns 4
        stack.isEmpty(); // returns false

Example 2:
    Input:
        ["QueueStack", "isEmpty"]
        [[]]
    Output: [null, true]
    Explanation:
        QueueStack stack = new QueueStack();
        stack.isEmpty(); // returns true

Constraints:
    1 <= numbers of calls made <= 100
    1 <= x <= 100

Worked example:
    1. Push 4, then enqueue 7. Rotate the older item 4 behind it.
    2. The queue now reads [7, 4] from front to rear.
    3. Pop returns 7 and top returns the remaining 4.

Source:
https://takeuforward.org/practice/dsa/implement-stack-using-queue
"""

from queue import Queue

# =====================================================
# Solution:
# Approach: Rotate one FIFO queue after adding the new item.
# Pattern: Moving older values behind the new one puts the newest at the front.


class QueueStack:
    """
    Steps:
    - Enqueue the new value, then move each older value from front to rear.
    - Pop or inspect the front to get the stack's top.

    Related: Implement Stack using Arrays.
    """

    def __init__(self):
        # Queue
        self.q = Queue()

    # Method to push element in the stack
    def push(self, x):
        # Get size
        s = self.q.qsize()
        # Add element
        self.q.put(x)

        # Move elements before new element to back
        for _ in range(s):
            self.q.put(self.q.get())

    # Method to pop element from stack
    def pop(self):
        # Get front element
        n = self.q.queue[0]
        # Remove front element
        self.q.get()
        # Return removed element
        return n

    # Method to return the top of stack
    def top(self):
        # Return front element
        return self.q.queue[0]

    # Method to check if the stack is empty
    def isEmpty(self):
        return self.q.empty()

# SC: O(k).
