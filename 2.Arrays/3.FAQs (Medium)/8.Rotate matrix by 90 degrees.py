"""
Rotate matrix by 90 degrees

Given an N * N 2D integer matrix, rotate the matrix by 90 degrees clockwise.

The rotation must be done in place, meaning the input 2D matrix must be modified
directly.

Example 1:
    Input: matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    Output: matrix = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

Example 2:
    Input: matrix = [[0, 1, 1, 2], [2, 0, 3, 1], [4, 5, 0, 5], [5, 6, 7, 0]]
    Output: matrix = [[5, 4, 2, 0], [6, 5, 0, 1], [7, 0, 3, 1], [0, 5, 1, 2]]

Constraints:
    n == matrix.length.
    n == matrix[i].length.
    1 <= n <= 100.
    -10^4 <= matrix[i][j] <= 10^4
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two nested loops map cells into a new matrix.
# Pattern: Use a buffer when a direct coordinate move would overwrite a cell.


class SolutionBrute:
    """
    Steps:
    - initialize a dummy matrix to store the elemens in rotated order.
    - Iterate in the array using nested for loops say (i) for row and (j) for
      columns and take the elements of the first row of matrix, put it in last
      column of the dummy matrix. Repeat this process until index i crosses
      sizeOfArray
    - Again, copy the elements of the dummy matrix to the original matrix and
      finally, return the original matrix.

    Related: Set Matrix Zeroes and Print the matrix in spiral manner.
    """

    # Function to rotate the given matrix by 90 degrees clockwise

    def rotateMatrix(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        # Initialize new matrix to store rotated values
        rotated = [[0] * n for _ in range(n)]

        # Perform rotation logic
        for i in range(n):
            for j in range(n):
                rotated[j][n - i - 1] = matrix[i][j]

        # Copy rotated elements back to original matrix
        for i in range(n):
            matrix[i] = rotated[i]

# TC: O(N2) +O(N2), to linearly iterate and put elements into dummy matrix and
#     another O(N2) to copy elements of dummy matrix back to original matrix.
# SC: O(N2), to store the elements in the dummy matrix.

# =====================================================
# Optimal:
# Approach: In-place transpose followed by reversing each row.
# Pattern: A square matrix rotation can be built from two in-place flips.


class Solution:
    """
    Steps:
    - Run nested for loop say(i) for row and (j) for column to iterate the
      matrix and transpose the matrix to change rows to columns and columns to
      rows.
    - Loop again to reverse each row of the matrix. Finally return the matrix.

    Related: Set Matrix Zeroes and Print the matrix in spiral manner.
    """

    # Rotate the given matrix by 90 degrees clockwise.
    def rotateMatrix(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        # Transpose the matrix
        for i in range(n):
            for j in range(i):
                # Swap elements across the diagonal
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Reverse each row of the matrix
        for i in range(n):
            for j in range(n // 2):
                # Swap elements symmetrically
                matrix[i][j], matrix[i][n - 1 - j] = (
                    matrix[i][n - 1 - j], matrix[i][j]
                )

# TC: O(N2) +O(N2), to linearly iterate and find transpose of the matrix and
#     another O(N2) to find the reverse of each row.
# SC: O(1), as no extra space is being used.
