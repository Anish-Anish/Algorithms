"""
Next Greater Element

Given an array arr of size n containing elements, find the next greater element
for each element in the array in the order of their appearance.

The next greater element of an element in the array is the nearest element on
the right that is greater than the current element.

If there does not exist a next greater element for the current element, then the
next greater element for that element is -1.

Example 1:
    Input: arr = [1, 3, 2, 4]
    Output: [3, 4, 4, -1]
    Explanation: In the array, the next larger element to 1 is 3, 3 is 4, 2 is 4
        and for 4 is -1, since it does not exist.

Example 2:
    Input: arr = [6, 8, 0, 1, 3]
    Output: [8, -1, 1, 3, -1]
    Explanation: In the array, the next larger element to 6 is 8, for 8 there is
        no larger elements hence it is -1, for 0 it is 1 , for 1 it is 3 and
        then for 3 there is no larger element on the right and hence -1.

Constraints:
    1 <= n <= 10^5
    0 <= arr[i] <= 10^9

Worked example:
    1. For [2, 1, 3, 2], both 2 at index 0 and 1 at index 1 first find 3 to
       their right.
    2. The 3 and the final 2 have no larger value to their right.
    3. The answer is [3, 3, -1, -1].

Source:
https://takeuforward.org/practice/dsa/next-greater-element
"""

# =====================================================
# Brute:
# Approach: Scan right from every index until a larger value appears.
# Pattern: The first qualifying value to the right is the answer.


class SolutionBrute:
    """
    Steps:
    - For each element, inspect later values in order.
    - Record the first strictly larger value or leave the default -1.

    Related: Next Greater Element - 2.
    """

    # Function to find the next greater
    # element for each element in the array
    def nextLargerElement(self, arr):

        n = len(arr) # size of array

        # To store the next greater elements
        ans = [-1] * n

        for i in range(n):

            # Get the current element
            currEle = arr[i]

            # Nested loop to get the
            # next greater element
            for j in range(i + 1, n):

                # If the next greater element is found
                if arr[j] > currEle:

                    # Store the next greater element
                    ans[i] = arr[j]

                    # Break from the loop
                    break

        # Return the answer
        return ans

# TC: O(N^2).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Right-to-left monotonic stack of candidate values.
# Pattern: A nearer value dominates any smaller or equal candidate behind it.


class Solution:
    """
    Steps:
    - Pop values at most the current value.
    - Use the top if present, then push the current value.

    Related: Next Greater Element - 2.
    """

    # Function to find the next greater
    # element for each element in the array
    def nextLargerElement(self, arr):

        n = len(arr) # size of array

        # To store the next greater elements
        ans = [-1] * n

        # Stack to get elements in LIFO fashion
        st = []

        # Start traversing from the back
        for i in range(n - 1, -1, -1):

            # Get the current element
            currEle = arr[i]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the greater element
            while st and st[-1] <= currEle:
                st.pop()

            # If the greater element is not
            # found, stack will be empty
            if not st:
                ans[i] = -1
            else:
                # Else store the answer
                ans[i] = st[-1]

            # Push the current element in the stack
            # maintaining the decreasing order
            st.append(currEle)

        # Return the result
        return ans

# TC: O(N).
# SC: O(N).
