"""
Implement Stack using Arrays

Implement a Last-In-First-Out (LIFO) stack using an array. The implemented stack
should support the following operations: push, pop, peek, and isEmpty.

You will be provided two arrays operations which contains what operation need to
perform and nums which contains the values corresponding to the operations.

Implement the ArrayStack class:

void push(int x): Pushes element x onto the stack.

int pop(): Removes and returns the top element of the stack.

int top(): Returns the top element of the stack without removing it.

boolean isEmpty(): Returns true if the stack is empty, false otherwise.

Please note that this section might seem a bit difficult without prior knowledge
on what stacks is, we will soon try to add basics concepts for your ease! If you
know the concepts already please go ahead to give a shot to the problem. Cheers!

Example 1:
    Input: operations = ["ArrayStack", "push", "push", "top", "pop", "isEmpty"]
        nums = [[], [5], [10], [], [], []]
    Output: [null, null, null, 10, 10, false]
    Explanation:
        ArrayStack stack = new ArrayStack();
        stack.push(5);
        stack.push(10);
        stack.top(); // returns 10
        stack.pop(); // returns 10
        stack.isEmpty(); // returns false

Example 2:
    Input: operations = ["ArrayStack","isEmpty", "push", "pop", "isEmpty"]
        nums = [[], [], [1], [], []]
    Output: [null, true, null, 1, true]
    Explanation:
        ArrayStack stack = new ArrayStack();
        stack.push(1);
        stack.pop(); // returns 1
        stack.isEmpty(); // returns true

Constraints:
    1 <= numbers of calls made <= 100
    1 <= x <= 100

Worked example:
    1. Push 4 into slot 0, then push 7 into slot 1.
    2. The top index is 1, so top and the next pop both return 7.
    3. After the pop, the top index is 0 and the stack still contains 4.

Source:
https://takeuforward.org/practice/dsa/implement-stack-using-arrays
"""

# =====================================================
# Solution:
# Approach: Use a fixed array and a top index.
# Pattern: Only the most recently pushed element needs to be accessible.


class ArrayStack:
    """
    Steps:
    - Advance the top index on push and store the value there.
    - Read the same slot on top or pop. Decrement only on pop.

    Related: Implement stack using Linkedlist.
    """

    # Constructor
    def __init__(self, size=1000):
        # Array to hold elements
        self.stackArray = [0] * size
        # Maximum capacity
        self.capacity = size
        # Initialize stack as empty
        self.topIndex = -1

    # Pushes element x
    def push(self, x):
        if self.topIndex >= self.capacity - 1:
            print("Stack overflow")
            return
        self.topIndex += 1
        self.stackArray[self.topIndex] = x

    # Removes and returns top element
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            # Return invalid value
            return -1
        top_element = self.stackArray[self.topIndex]
        self.topIndex -= 1
        return top_element

    # Returns top element
    def top(self):
        if self.isEmpty():
            print("Stack is empty")
            return -1
        return self.stackArray[self.topIndex]

    # Returns true if the
    # stack is empty, false otherwise
    def isEmpty(self):
        return self.topIndex == -1

# TC: O(1).
# SC: O(N).
