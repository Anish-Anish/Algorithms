"""
Implement stack using Linkedlist

Implement a Last-In-First-Out (LIFO) stack using a singly linked list. The
implemented stack should support the following operations: push, pop, top, and
isEmpty.

Implement the LinkedListStack class:

void push(int x): Pushes element x onto the stack.

int pop(): Removes and returns the top element of the stack.

int top(): Returns the top element of the stack without removing it.

boolean isEmpty(): Returns true if the stack is empty, false otherwise.

Example 1:
    Input:
        ["LinkedListStack", "push", "push", "pop", "top", "isEmpty"]
        [[], [3], [7], [], [], []]
    Output: [null, null, null, 7, 3, false]
    Explanation:
        LinkedListStack stack = new LinkedListStack();
        stack.push(3);
        stack.push(7);
        stack.pop(); // returns 7
        stack.top(); // returns 3
        stack.isEmpty(); // returns false

Example 2:
    Input:
        ["LinkedListStack", "isEmpty"]
        [[]]
    Output: [null, true]
    Explanation:
        LinkedListStack stack = new LinkedListStack();
        stack.isEmpty(); // returns true

Constraints:
    1 <= numbers of calls made <= 100
    1 <= x <= 100

Worked example:
    1. Push 4 to create the head. Push 7 by pointing it to 4 and replacing the
       head.
    2. Pop removes 7 and advances the head to 4.
    3. Top now returns 4.

Source:
https://takeuforward.org/practice/dsa/implement-stack-using-linkedlist
"""

class Node:
    def __init__(self, d):
        self.val = d
        self.next = None

# =====================================================
# Solution:
# Approach: Use the head of a singly linked list as the top.
# Pattern: Prepending and removing the head both take one link change.


class LinkedListStack:
    """
    Steps:
    - Point each new node at the old head and promote it.
    - On pop, return the head's value and advance the head.

    Related: Implement Stack using Arrays.
    """

    def __init__(self):
        self.head = None  # Top of Stack
        self.size = 0  # Size

    # Method to push an element onto the stack
    def push(self, x):
        # Creating a node
        element = Node(x)

        element.next = self.head  # Updating the pointers
        self.head = element  # Updating the top

        # Increment size by 1
        self.size += 1

    # Method to pop an element from the stack
    def pop(self):
        # If the stack is empty
        if self.head is None:
            return -1  # Pop operation cannot be performed

        value = self.head.val  # Get the top value
        temp = self.head  # Store the top temporarily
        self.head = self.head.next  # Update top to next node
        del temp  # Delete old top node
        self.size -= 1  # Decrement size

        return value  # Return data

    # Method to get the top element of the stack
    def top(self):
        # If the stack is empty
        if self.head is None:
            return -1  # Top element cannot be accessed

        return self.head.val  # Return the top

    # Method to check if the stack is empty
    def isEmpty(self):
        return self.size == 0

# TC: O(1).
# SC: O(N).
