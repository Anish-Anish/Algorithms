"""
Implement Queue using Stack

Implement a First-In-First-Out (FIFO) queue using two stacks. The implemented
queue should support the following operations: push, pop, peek, and isEmpty.

Implement the StackQueue class:

void push(int x): Adds element x to the end of the queue.

int pop(): Removes and returns the front element of the queue.

int peek(): Returns the front element of the queue without removing it.

boolean isEmpty(): Returns true if the queue is empty, false otherwise.

Example 1:
    Input:
        ["StackQueue", "push", "push", "pop", "peek", "isEmpty"]
        [[], [4], [8], [], [], []]
    Output: [null, null, null, 4, 8, false]
    Explanation:
        StackQueue queue = new StackQueue();
        queue.push(4);
        queue.push(8);
        queue.pop(); // returns 4
        queue.peek(); // returns 8
        queue.isEmpty(); // returns false

Example 2:
    Input:
        ["StackQueue", "isEmpty"]
        [[]]
    Output: [null, true]
    Explanation:
        StackQueue queue = new StackQueue();
        queue.isEmpty(); // returns true

Constraints:
    1 <= numbers of calls made <= 100
    1 <= x <= 100

Worked example:
    1. Push 4 and 7. Arrange them so that 4 will be popped first.
    2. In the lazy-transfer variant, reverse the input stack when the first pop
       is requested.
    3. Pop returns 4 and peek then returns 7.

Source:
https://takeuforward.org/practice/dsa/implement-queue-using-stack
"""

# =====================================================
# Solution 1:
# Approach: Reorder both stacks on push so the oldest item stays on top.
# Pattern: Putting the oldest value on top gives direct FIFO removals.


class StackQueue1:
    """
    Steps:
    - Move the old values aside, push the new value, then restore the old
      values.
    - Pop or peek from the first stack. This variant names its empty check
      is_empty.

    Related: Implement Queue using Arrays.
    """

    def __init__(self):
        # Constructor
        self.st1 = []
        self.st2 = []

    # Method to push elements in the queue
    def push(self, x):
        # Pop out elements from the first stack
        # and push on top of the second stack
        while self.st1:
            self.st2.append(self.st1.pop())

        # Insert the desired element
        self.st1.append(x)

        # Pop out elements from the second stack
        # and push back on top of the first stack
        while self.st2:
            self.st1.append(self.st2.pop())

    # Method to pop element from the queue
    def pop(self):
        # Edge case
        if not self.st1:
            print("Stack is empty")
            return -1  # Representing empty stack

        # Get the top element
        top_element = self.st1.pop()  # Perform the pop operation
        return top_element  # Return the popped value

    # Method to get the front element from the queue
    def peek(self):
        # Edge case
        if not self.st1:
            print("Stack is empty")
            return -1  # Representing empty stack

        # Return the top element
        return self.st1[-1]

    # Method to find whether the queue is empty
    def is_empty(self):
        return not self.st1

# TC: O(N).
# SC: O(2N).

# =====================================================
# Solution 2:
# Approach: Move values from the input stack to the output stack on demand.
# Pattern: Reversing a batch once puts its oldest value on top for FIFO access.


class StackQueue:
    """
    Steps:
    - Push new items onto the input stack.
    - Transfer only when the output stack is empty, then pop or peek there.

    Related: Implement Queue using Arrays.
    """

    def __init__(self):
        # Initialize your data structure here
        self.input = []  # Stack to push elements
        self.output = [] # Stack to simulate FIFO order

    # Push element x to the back of queue
    def push(self, x: int):
        self.input.append(x)

    # Removes the element from in front of queue and returns that element
    def pop(self) -> int:
        # Shift input to output if output is empty
        if not self.output:
            while self.input:
                self.output.append(self.input.pop())

        # If queue is still empty, return -1 (or throw an error if preferred)
        if not self.output:
            print("Queue is empty, cannot pop.")
            return -1

        return self.output.pop()

    # Get the front element
    def peek(self) -> int:
        # Shift input to output if output is empty
        if not self.output:
            while self.input:
                self.output.append(self.input.pop())

        # If queue is still empty, return -1 (or throw an error if preferred)
        if not self.output:
            print("Queue is empty, cannot peek.")
            return -1

        return self.output[-1]

    # Returns true if the queue is empty, false otherwise
    def isEmpty(self) -> bool:
        return not self.input and not self.output

# TC: O(1).
# SC: O(2N).
