"""
Next Smaller Element

Given an array of integers arr, your task is to find the Next Smaller Element
(NSE) for every element in the array.

The Next Smaller Element for an element x is defined as the first element to the
right of x that is smaller than x.

If there is no smaller element to the right, then the NSE is -1.

Example 1:
    Input: arr = [4, 8, 5, 2, 25]
    Output: [2, 5, 2, -1, -1]
    Explanation:
        - For 4, the next smaller element is 2.
        - For 8, the next smaller element is 5.
        - For 5, the next smaller element is 2.
        - For 2, there is no smaller element to its right -> -1.
        - For 25, no smaller element exists -> -1.

Example 2:
    Input: arr = [10, 9, 8, 7]
    Output: [9, 8, 7, -1]
    Explanation:
        Each element’s next right neighbor is smaller.

Constraints:
    1 <= arr.length <= 10^5
    -10^9 <= arr[i] <= 10^9

Worked example:
    1. For [4, 2, 5, 1, 3], the first smaller value after 4 is 2.
    2. Both 2 and 5 first find 1, and the final two positions have no smaller
       successor.
    3. The answer is [2, 1, 1, -1, -1].

Source:
https://takeuforward.org/practice/dsa/next-smaller-element
"""

# =====================================================
# Brute Force:
# Approach: Scan right from each index for the first smaller value.
# Pattern: Later smaller values are irrelevant once the first match is found.


class SolutionBruteForce:
    """
    Steps:
    - Visit the suffix in order for each start.
    - Record the first strictly smaller value or keep -1.

    Related: Next Greater Element.
    """

    # Function to find Next Smaller Element for each element in array
    def nextSmallerElements(self, arr):
        # Get the length of input array
        n = len(arr)
        # Initialize result array with -1
        result = [-1] * n

        # Traverse each element
        for i in range(n):
            # Check all elements to the right
            for j in range(i + 1, n):
                # If smaller element found
                if arr[j] < arr[i]:
                    # Record it as NSE
                    result[i] = arr[j]
                    # Stop further checking
                    break

        # Return the result array
        return result

# TC: O(n²).
# SC: O(n).

# =====================================================
# Optimal:
# Approach: Right-to-left monotonic stack of smaller candidates.
# Pattern: A nearer smaller value makes any larger value behind it unnecessary.


class Solution:
    """
    Steps:
    - Remove candidates greater than or equal to the current value.
    - Use the stack top as the answer when present, then push the current value.

    Related: Next Greater Element.
    """

    # Function to find Next Smaller Element for each element using stack
    def nextSmallerElements(self, arr):
        # Get length of input array
        n = len(arr)
        # Initialize result array with -1
        result = [-1] * n
        # Stack to keep potential next smaller elements
        st = []

        # Traverse the array from right to left
        for i in range(n-1, -1, -1):
            # Pop elements from stack that are greater or equal
            while st and st[-1] >= arr[i]:
                st.pop()
            # If stack is not empty, top is the next smaller element
            if st:
                result[i] = st[-1]
            # Push current element onto stack
            st.append(arr[i])

        # Return result array
        return result

# TC: O(n).
# SC: O(n).
