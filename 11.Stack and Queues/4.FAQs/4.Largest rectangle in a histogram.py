"""
Largest rectangle in a histogram

Given an array of integers heights representing the histogram's bar height where
the width of each bar is 1 return the area of the largest rectangle in the
histogram.

Example 1:
    Input: heights = [2, 1, 5, 6, 2, 3]
    Output: 10
    Explanation: The largest rectangle is highlighted, which has an area of 5*2
        = 10 units.

Example 2:
    Input: heights = [3, 5, 1, 7, 5, 9]
    Output: 15
    Explanation: The largest rectangle has an area of 5*3 = 15 units.

Constraints:
    1 <= heights.length <= 10^5
    0 <= heights[i] <= 10^4

Worked example:
    1. For heights [2, 4, 4, 1], the two height-4 bars span width 2 and give
       area 8.
    2. The height-2 bar can extend over the first three bars for area 6.
    3. The final height-1 bar can span all four for area 4, so 8 is largest.

Source:
https://takeuforward.org/practice/dsa/largest-rectangle-in-a-histogram
"""

# =====================================================
# Brute Force Approach:
# Approach: Precompute both nearest strictly smaller indices with stacks.
# Pattern: A bar limits the rectangle until a strictly shorter bar blocks it.


class SolutionBruteForceApproach:
    """
    Steps:
    - Compute the smaller boundary on each side of every bar.
    - Multiply each height by the width between its two boundaries.

    Related: Maximum Rectangles.
    """

    # Function to find the indices of
    # next smaller elements
    def findNSE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Start traversing from the back
        for i in range(n - 1, -1, -1):

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the smaller element
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else n

            # Push the index of current
            # element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the indices of
    # previous smaller elements
    def findPSE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Traverse on the array
        for i in range(n):

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # elements is not the smaller element
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else -1

            # Push the index of current
            # element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the largest rectangle area
    def largestRectangleArea(self, heights):

        # Determine the next and
        # previous smaller elements
        nse = self.findNSE(heights)
        pse = self.findPSE(heights)

        # To store largest area
        largestArea = 0

        # To store current area
        area = 0

        # Traverse on the array
        for i in range(len(heights)):

            # Calculate current area
            area = heights[i] * (nse[i]-pse[i]-1)

            # Update largest area
            largestArea = max(largestArea, area)

        # Return largest area found
        return largestArea

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal Approach:
# Approach: Compute rectangle areas as a monotonic stack is popped.
# Pattern: A smaller incoming bar fixes the right limit of taller pending bars.


class Solution:
    """
    Steps:
    - When a bar is popped, use the new stack top as its left boundary.
    - Treat the end as the right boundary for bars still on the stack.

    Related: Maximum Rectangles.
    """

    # Function to find the largest rectangle area
    def largestRectangleArea(self, heights):
        n = len(heights)  # Size of array

        # Stack
        st = []

        # To store largest area
        largestArea = 0

        # To store current area
        area = 0

        # To store the indices of next
        # and previous smaller elements
        nse = pse = 0

        # Traverse on the array
        for i in range(n):

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # elements is not the smaller element
            while st and heights[st[-1]] >= heights[i]:

                # Get the index of top of stack
                ind = st.pop()

                # Update the index of previous smaller element
                pse = st[-1] if st else -1

                # Next smaller element index for \
                # the popped element is current index
                nse = i

                # Calculate the area of the popped element
                area = heights[ind] * (nse - pse - 1)

                # Update the maximum area
                largestArea = max(largestArea, area)

            # Push the current index in stack
            st.append(i)

        # For elements that are not popped from stack
        while st:

            # NSE for such elements is size of array
            nse = n

            # Get the index of top of stack
            ind = st.pop()

            # Update the previous smaller element
            pse = st[-1] if st else -1

            # Calculate the area of the popped element
            area = heights[ind] * (nse - pse - 1)

            # Update the maximum area
            largestArea = max(largestArea, area)

        # Return largest area found
        return largestArea

# TC: O(N).
# SC: O(N).
