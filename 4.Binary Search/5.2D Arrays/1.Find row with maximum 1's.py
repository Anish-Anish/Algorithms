"""
Find row with maximum 1's

Given a non-empty grid mat consisting of only 0s and 1s, where all the rows are
sorted in ascending order, find the index of the row with the maximum number of
ones.

If two rows have the same number of ones, consider the one with a smaller index.
If no 1 exists in the matrix, return -1.

Example 1:
    Input: mat = [ [1, 1, 1], [0, 0, 1], [0, 0, 0] ]
    Output: 0
    Explanation:
        The row with the maximum number of ones is 0 (0 - indexed).

Example 2:
    Input: mat = [ [0, 0], [0, 0] ]
    Output: -1
    Explanation:
        The matrix does not contain any 1. So, -1 is the answer.

Constraints:
    n == mat.length
    m == mat[i].length
    1 <= n, m <= 100
    mat[i][j] is either 0 or 1.

Worked example:
    1. For rows [0, 0, 1] and [0, 1, 1], the first ones sit at columns 2 and 1.
    2. The rows have one and two ones, respectively, so row index 1 wins.

Source: https://takeuforward.org/practice/dsa/find-row-with-maximum-1's
"""

# =====================================================
# Linear Search:
# Approach: Scan every row and count its ones.
# Pattern: A direct count works regardless of where the ones start.


class SolutionLinearSearch:
    """
    Steps:
    - Sum the entries of each binary row.
    - Update the best index only when the count strictly improves.

    Related: Matrix Median.
    """

    # Function to find the row
    # with the maximum number of 1's
    def rowWithMax1s(self, mat):
        n = len(mat)
        m = len(mat[0])
        # Variable to store the
        # maximum count of 1's found
        cnt_max = 0

        # Variable to store the index
        # of the row with max 1's
        index = -1

        # Traverse the matrix row by row
        for i in range(n):

            # Counter for 1's
            # in the current row
            cnt_ones = 0

            # Count the number of
            # 1's in the current row
            for j in range(m):
                cnt_ones += mat[i][j]

            # Update cnt_max and index if current
            # row has more 1's than previously found
            if cnt_ones > cnt_max:
                cnt_max = cnt_ones
                index = i

        # Return the index of the row
        # with the maximum number of 1's
        return index

# TC: O(n * m).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Find each row's first one with lower bound.
# Pattern: In a sorted binary row, ones form a suffix starting at the first 1.


class SolutionBinarySearch:
    """
    Steps:
    - Find the first index holding a one in each row.
    - Subtract that index from the row width and keep the highest count.

    Related: Matrix Median.
    """

    # Helper function to find the lower bound of 1.
    def lowerBound(self,arr, n, x):
        low, high = 0, n - 1
        ans = n

        while low <= high:
            mid = (low + high) // 2

            # If element at mid is greater than or equal
            # to x then it could be a possible answer.
            if arr[mid] >= x:
                ans = mid

                # Look for smaller index on the left
                high = mid - 1
            else:
                low = mid + 1

        # Return the answer
        return ans

    # Function to find the row
    # with the maximum number of 1's
    def rowWithMax1s(self, mat):
        n = len(mat)
        m = len(mat[0])

        # Variable to store the
        # maximum count of 1's found
        cnt_max = 0

        # Variable to store the index
        # of the row with max 1's
        index = -1

        # Traverse each row of the matrix
        for i in range(n):
            # Get the number of 1's
            cnt_ones = m - self.lowerBound(mat[i], m, 1)

            # If the current count is greater than
            # maximum, store the index of current row
            # and update the maximum count.
            if cnt_ones > cnt_max:
                cnt_max = cnt_ones
                index = i

        # Return the index of the row
        # with the maximum number of 1's
        return index

# TC: O(n log(m + 1)).
# SC: O(1).

# =====================================================
# Most Optimal:
# Approach: Walk from the top-right cell, moving left on ones.
# Pattern: A later row beats the best only if its ones start farther left.


class Solution:
    """
    Steps:
    - Start at the top right and move left for each one, recording its row.
    - On zero, go to the next row at the same column.

    Related: Matrix Median.
    """

    # Function to find the row with the maximum number of 1s.
    def rowWithMax1s(self, mat):
        # Store the number of rows and columns in the matrix.
        n = len(mat)
        m = len(mat[0])

        # Start from the top-right corner of the matrix.
        row = 0
        col = m - 1
        ans = -1

        # Traverse the matrix by moving left or down.
        while row < n and col >= 0:
            # If the current element is 1, move left to find more 1s.
            if mat[row][col] == 1:
                ans = row
                col -= 1

            # If the current element is 0, move down to the next row.
            else:
                row += 1

        # Return the row index with the maximum number of 1s.
        return ans

# TC: O(n + m).
# SC: O(1).
