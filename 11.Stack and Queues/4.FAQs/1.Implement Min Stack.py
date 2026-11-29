"""
Implement Min Stack

Design a stack that supports the following operations in constant time: push,
pop, top, and retrieving the minimum element.

Implement the MinStack class:

MinStack(): Initializes the stack object.

void push(int val): Pushes the element val onto the stack.

void pop(): removes the element on the top of the stack.

int top(): gets the top element of the stack.

int getMin(): retrieves the minimum element in the stack.

Example 1:
    Input:
        ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"]
        [ [], [-2], [0], [-3], [ ], [ ], [ ], [ ] ]
    Output:
        [null, null, null, null, -3, null, 0, -2]
    Explanation:
        MinStack minStack = new MinStack();
        minStack.push(-2);
        minStack.push(0);
        minStack.push(-3);
        minStack.getMin(); // returns -3
        minStack.pop();
        minStack.top(); // returns 0
        minStack.getMin(); // returns -2

Example 2:
    Input:
        ["MinStack", "push", "push", "getMin", "push", "pop", "getMin", "top"]
        [ [ ], [5], [1], [ ], [3], [ ], [ ], [ ] ]
    Output:
        [null, null, null, 1, null, null, 1, 1]
    Explanation:
        MinStack minStack = new MinStack();
        minStack.push(5);
        minStack.push(1);
        minStack.getMin(); // returns 1
        minStack.push(3);
        minStack.pop();
        minStack.getMin(); // returns 1
        minStack.top(); // returns 1

Constraints:
    -10^5 <= val <= 10^5
    Methods pop, top and getMin operations will always be called on non-empty
        stacks.
    At most 5*10^4 calls will be made to push, pop, top, and getMin.

Worked example:
    1. Push -2 and 4. The minimum is -2.
    2. Push -5 to make it the new minimum. In the encoded variant, its stored
       marker is -8.
    3. Pop -5 to restore minimum -2. Top now returns 4.

Source:
https://takeuforward.org/practice/dsa/implement-min-stack
"""

# =====================================================
# Brute Force Approach:
# Approach: Store each element alongside the minimum so far.
# Pattern: Saving each prefix minimum makes pop restore it directly.


class MinStackBruteForceApproach:
    """
    Steps:
    - Push a pair containing the new value and the new minimum.
    - Read the top pair for top and getMin. Pop removes both together.

    Related: Implement Stack using Arrays.
    """

    # Empty Constructor
    def __init__(self):
        # Initialize a stack
        self.st = []

    # Method to push a value in stack
    def push(self, value):
        # If stack is empty
        if not self.st:
            # Push current value as minimum
            self.st.append((value, value))
            return

        # Update the current minimum
        mini = min(self.getMin(), value)

        # Add the pair to the stack
        self.st.append((value, mini))

    # Method to pop a value from stack
    def pop(self):
        # Using in-built pop method
        self.st.pop()

    # Method to get the top of stack
    def top(self):
        # Return the top value
        return self.st[-1][0]

    # Method to get the minimum in stack
    def getMin(self):
        # Return the minimum
        return self.st[-1][1]

# TC: O(1).
# SC: O(2*N).

# =====================================================
# Optimal Approach:
# Approach: Encode a new minimum in the stored stack value.
# Pattern: A value below the current minimum can encode the previous minimum.


class MinStack:
    """
    Steps:
    - For a new minimum x, push 2 * x - old_min and save x as the minimum.
    - When popping an encoded value y, restore the old minimum as 2 * min - y.

    Related: Implement Stack using Arrays.
    """

    def __init__(self):
        # Initialize a stack
        self.st = []
        # To store the minimum value
        self.mini = None

    # Method to push a value in stack
    def push(self, value):
        # If stack is empty
        if not self.st:
            # Update the minimum value
            self.mini = value

            # Push current value as minimum
            self.st.append(value)
            return

        # If the value is greater than the minimum
        if value > self.mini:
            self.st.append(value)
        else:
            # Add the modified value to stack
            self.st.append(2 * value - self.mini)
            # Update the minimum
            self.mini = value

    # Method to pop a value from stack
    def pop(self):
        # Base case
        if not self.st:
            return

        # Get the top
        x = self.st.pop()

        # If the modified value was added to stack
        if x < self.mini:
            # Update the minimum
            self.mini = 2 * self.mini - x

    # Method to get the top of stack
    def top(self):
        # Base case
        if not self.st:
            return -1

        # Get the top
        x = self.st[-1]

        # Return top if minimum is less than the top
        if self.mini < x:
            return x

        # Otherwise return mini
        return self.mini

    # Method to get the minimum in stack
    def getMin(self):
        # Return the minimum
        return self.mini

# TC: O(1).
# SC: O(N).
