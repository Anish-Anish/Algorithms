"""
Reverse a Stack

You are given a stack of integers. Your task is to reverse the stack using
recursion. You may only use standard stack operations (push, pop, top/peek,
isEmpty). You are not allowed to use any loop constructs or additional data
structures like arrays or queues.

Your solution must modify the input stack in-place to reverse the order of its
elements.

Example 1:
    Input: stack = [4, 1, 3, 2]
    Output: [2, 3, 1, 4]

Example 2:
    Input: stack = [10, 20, -5, 7, 15]
    Output: [15, 7, -5, 20, 10]

Constraints:
    1 <= N <= 100 (where N is the number of elements in the stack)
    Must use only recursion (no loops or built-in reverse methods)
    Auxiliary space allowed: O(N) (due to recursion stack)

Worked example:
    1. Start with [1, 2, 3], with 3 at the top. Pop 3, then recursively reverse
       [1, 2].
    2. Insert 3 under the reversed [2, 1]. The resulting stack is [3, 2, 1].

Source: https://takeuforward.org/practice/dsa/reverse-a-stack
"""

# =====================================================
# Solution:
# Approach: Recursive pop and recursive insertion at the bottom.
# Pattern: Use recursion to reach the bottom through pops from the top.


class Solution:
    """
    Steps:
    - Pop the top item and recursively reverse the shortened stack.
    - Insert the saved item at the bottom by popping and restoring the others.

    Related: Power Set.
    """

    # Helper to insert element at bottom
    def insertAtBottom(self, stack, x):
        if not stack:
            stack.append(x)
            return
        top = stack.pop()
        self.insertAtBottom(stack, x)
        stack.append(top)

    # Recursive reverse
    def reverseStack(self, stack):
        if not stack:
            return
        top = stack.pop()
        self.reverseStack(stack)
        self.insertAtBottom(stack, top)

# TC: O(n^2).
# SC: O(n) stack.
