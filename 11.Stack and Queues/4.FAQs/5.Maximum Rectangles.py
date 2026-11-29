"""
Maximum Rectangles

Given a m x n binary matrix filled with 0's and 1's, find the largest rectangle
containing only 1's and return its area.

Example 1:
    Input: matrix = [[1, 0, 1, 0, 0], [1, 0, 1, 1, 1], [1, 1, 1, 1, 1], [1, 0,
        0, 1, 0]]
    Output: 6
    Explanation: The highlighted part depicts the rectangle with the largest
        area i.e. 6.

Example 2:
    Input: matrix = [[1]]
    Output: 1
    Explanation: In this case, there is only one rectangle with area 1.

Constraints:
    1<=n,m<= 1000
    0<=matrix[i][j]<=1

Worked example:
    1. For rows [1, 0, 1], [1, 1, 1], and [0, 1, 1], the bottom histogram is [0,
       2, 3].
    2. Its last two columns share a height of 2, forming a 2 by 2 rectangle.
    3. No row yields a larger area, so return 4.

Source:
https://takeuforward.org/practice/dsa/maximum-rectangles
"""

# =====================================================
# Using Stack/Queues:
# Approach: Turn each matrix row into a histogram of vertical runs.
# Pattern: Every all-ones rectangle is a histogram rectangle at its bottom row.


class Solution:
    """
    Steps:
    - Update each column's vertical run length after reading a row.
    - Use a monotonic stack to compute that row's largest histogram rectangle.

    Related: Largest rectangle in a histogram.
    """

    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0
        n = len(heights)

        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                h = heights[stack.pop()]
                left = stack[-1] if stack else -1
                width = i - left - 1
                max_area = max(max_area, h * width)
            stack.append(i)

        while stack:
            h = heights[stack.pop()]
            left = stack[-1] if stack else -1
            width = n - left - 1
            max_area = max(max_area, h * width)

        return max_area

    def maximalAreaOfSubMatrixOfAll1(self, matrix):
        n = len(matrix)
        m = len(matrix[0])

        heights = [0] * m
        max_area = 0

        for row in matrix:
            for j in range(m):
                if row[j] == 0:
                    heights[j] = 0
                else:
                    heights[j] += 1
            max_area = max(max_area, self.largestRectangleArea(heights))

        return max_area

# TC: O(N × M).
# SC: O(M).

# =====================================================
# Using DP:
# Approach: Store horizontal runs of ones and scan upward for heights.
# Pattern: Each added row can only reduce a rectangle's available width.


class SolutionUsingDP:
    """
    Steps:
    - Record consecutive ones ending at each cell from the left.
    - For each bottom-right cell, scan upward and keep the minimum width seen.

    Related: Largest rectangle in a histogram.
    """

    # Method to compute the maximal area of a submatrix consisting of all 1s
    def maximalAreaOfSubMatrixOfAll1(self, matrix):

        # If the matrix is empty, return 0
        if not matrix:
            return 0

        # Store the number of rows in the matrix
        n = len(matrix)

        # Store the number of columns in the matrix
        m = len(matrix[0])

        # DP table to store consecutive 1s ending at each cell in the row
        dp = [[0] * m for _ in range(n)]

        # Variable to store the maximum area found
        max_area = 0

        # Iterate over each row
        for i in range(n):

            # Iterate over each column
            for j in range(m):

                # Check if the current cell contains 1
                if matrix[i][j] == 1:

                    # Compute consecutive 1s ending at this cell in the current
                    # row
                    dp[i][j] = 1 if j == 0 else dp[i][j - 1] + 1

                    # Initialize width as the current consecutive 1s
                    width = dp[i][j]

                    # Traverse upwards to form rectangles with current cell as
                    # bottom-right corner
                    for k in range(i, -1, -1):

                        # If no 1s at this column in the upper row, break the
                        # loop
                        if dp[k][j] == 0:
                            break

                        # Update width as the minimum width seen so far
                        width = min(width, dp[k][j])

                        # Update maximum area using current width and height
                        max_area = max(max_area, width * (i - k + 1))

        # Return the maximum area of submatrix of all 1s found
        return max_area

# TC: O(N2 × M).
# SC: O(N × M).
