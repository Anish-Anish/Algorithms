"""
Set Matrix Zeroes

Given an m x n integer matrix matrix, if an element is 0, set its entire row and
column to 0. You must do it in place.

Example 1:
    Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
    Output: [[1,0,1],[0,0,0],[1,0,1]]
    Explanation:
        Element at position (1,1) is 0, so set entire row 1 and column 1 to 0.

Example 2:
    Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
    Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
    Explanation:
        There are two zeroes: (0,0) and (0,3).
        Row 0 → all elements become 0
        Column 0 and column 3 → all elements become 0

Constraints:
    m == matrix.length
    n == matrix[0].length
    1 <= m, n <= 200
    -2^31 <= matrix[i][j] <= 2^31 - 1
"""

# =====================================================
# Brute:
# Approach: Two passes using separate row and column marker arrays.
# Pattern: Mark from original zeros before writing any new zeros.


class SolutionBrute:
    """
    Steps:
    - Create two arrays: one to mark the rows and another to mark the columns
      that need to be zeroed.
    - Traverse the matrix to identify the rows and columns that contain 0s.
    - After marking, traverse the matrix again, and for each marked row and
      column, set all elements in those rows and columns to 0.

    Related: Rotate matrix by 90 degrees and Print the matrix in spiral manner.
    """

    # Method to set entire rows and columns to 0 if a 0 is found in the matrix
    def setZeroes(self, matrix):
        m = len(matrix)  # Number of rows
        n = len(matrix[0])  # Number of columns

        rows = [False] * m  # To mark rows to be set to 0
        cols = [False] * n  # To mark columns to be set to 0

        # Step 1: Identify rows and columns to be set to 0
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    rows[i] = True
                    cols[j] = True

        # Step 2: Set the corresponding rows and columns to 0
        for i in range(m):
            for j in range(n):
                if rows[i] or cols[j]:
                    matrix[i][j] = 0

# TC: O(m * n), because we are still visiting every element in the matrix twice:
#     once to mark rows and columns and once to set the zeroes.
# SC: O(m + n), since we need two extra arrays of size m and n for row and
#     column marking.

# =====================================================
# Optimal:
# Approach: Reuse the first row and column as markers, with two flags.
# Pattern: When space is tight, store row and column flags in the matrix.


class Solution:
    """
    Steps:
    - Use the first row and the first column to mark which rows and columns need
      to be set to zero.
    - If the first row or the first column needs to be zeroed, use additional
      variables to remember this.
    - Traverse the matrix and mark the first row and first column accordingly.
    - Finally, use the first row and column markers to set the respective rows
      and columns to zero.

    Related: Rotate matrix by 90 degrees and Print the matrix in spiral manner.
    """

    # Method to set entire rows and columns to 0 if a 0 is found in the matrix
    def setZeroes(self, matrix):
        # Number of rows
        m = len(matrix)

        # Number of columns
        n = len(matrix[0])

        # Flag to check if the first row needs to be zeroed
        firstRowZero = False

        # Flag to check if the first column needs to be zeroed
        firstColZero = False

        # Step 1: Check if the first column needs to be zeroed
        for i in range(m):
            if matrix[i][0] == 0:
                firstColZero = True
                break

        # Check if the first row needs to be zeroed
        for j in range(n):
            if matrix[0][j] == 0:
                firstRowZero = True
                break

        # Step 2: Use first row and first column to mark zero rows and columns
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    # Mark the first column of the current row
                    matrix[i][0] = 0

                    # Mark the first row of the current column
                    matrix[0][j] = 0

        # Step 3: Set matrix elements to zero based on markers
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Step 4: Zero the first row if needed
        if firstRowZero:
            for j in range(n):
                matrix[0][j] = 0

        # Step 5: Zero the first column if needed
        if firstColZero:
            for i in range(m):
                matrix[i][0] = 0

# TC: O(m * n), because we still need to traverse every element in the matrix.
# SC: O(1), since we do not use any extra space aside from the matrix itself.
