"""
Next Greater Element - 2

Given a circular integer array arr, return the next greater element for every
element in arr.

The next greater element for an element x is the first element greater than x
that we come across while traversing the array in a clockwise manner.

If it doesn't exist, return -1 for that element.

Example 1:
    Input: arr = [3, 10, 4, 2, 1, 2, 6, 1, 7, 2, 9]
    Output: [10, -1, 6, 6, 2, 6, 7, 7, 9, 9, 10]
    Explanation:
        For the first element in arr i.e, 3, the greater element which comes
        next to it while traversing and is closest to it is 10. Hence,10 is
        present on index 0 in the resultant array. Now for the second element
        i.e, 10, there is no greater number and hence -1 is it’s next greater
        element (NGE). Similarly, we got the NGEs for all other elements present
        in arr.

Example 2:
    Input: arr = [5, 7, 1, 7, 6, 0]
    Output: [7, -1, 7, -1, 7, 5]
    Explanation:
        For the first element in arr i.e, 5, the greater element which comes
        next to it while traversing and is closest to it is 7. Now for the
        second element i.e, 7, there is no greater number and hence -1 is it’s
        next greater element (NGE). Similarly, we got the NGEs for all other
        elements present in arr.

Constraints:
    1 <= n<= 10^5
    0 <= arr[i] <= 10^9

Worked example:
    1. For [2, 1, 3, 2], the first two elements find 3 without wrapping.
    2. The 3 has no larger value. The last 2 wraps past 2 and 1 and reaches 3.
    3. The circular answer is [3, 3, -1, 3].

Source:
https://takeuforward.org/practice/dsa/next-greater-element---2
"""

# =====================================================
# Brute:
# Approach: Walk up to one lap right from every index.
# Pattern: Modulo indexing wraps the scan from the tail back to the head.


class SolutionBrute:
    """
    Steps:
    - Test the next n - 1 positions using indices modulo n.
    - Stop on the first strict increase or keep -1 if none exists.

    Related: Next Greater Element.
    """

    # Function to find the next greater element
    # for each element in the circular array
    def nextGreaterElements(self, arr):

        n = len(arr) # size of array

        # To store the next greater elements
        ans = [-1] * n

        for i in range(n):

            # Get the current element
            currEle = arr[i]

            # Nested loop to get the
            # next greater element
            for j in range(1, n):

                # Getting the hypothetical index
                ind = (j + i) % n

                # If the next greater element is found
                if arr[ind] > currEle:

                    # Store the next greater element
                    ans[i] = arr[ind]

                    # Break from the loop
                    break

        # Return the answer
        return ans

# TC: O(N^2).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Scan two virtual copies with a right-to-left monotonic stack.
# Pattern: A second virtual copy supplies the candidates past the array's end.


class Solution:
    """
    Steps:
    - Visit positions from 2n - 1 down to zero, using indices modulo n.
    - Pop smaller or equal values and write answers only in the original range.

    Related: Next Greater Element.
    """

    # Function to find the next greater
    # element for each element in the array
    def nextGreaterElements(self, arr):

        n = len(arr)  # size of array

        # To store the next greater elements
        ans = [-1] * n

        # Stack to get elements in LIFO fashion
        st = []

        # Start traversing from the back
        for i in range(2 * n - 1, -1, -1):

            # Get the actual index
            ind = i % n

            # Get the current element
            currEle = arr[ind]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the greater element
            while st and st[-1] <= currEle:
                st.pop()

            # Store the answer for the second half
            if i < n:

                # If the greater element is not
                # found, stack will be empty
                if st:
                    ans[i] = st[-1]

            # Push the current element in the stack
            # maintaining the decreasing order
            st.append(currEle)

        # Return the result
        return ans

# TC: O(N).
# SC: O(N).
