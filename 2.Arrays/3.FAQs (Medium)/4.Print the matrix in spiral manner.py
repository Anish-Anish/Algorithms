"""
Print the matrix in spiral manner

Given an M * N matrix, print the elements in a clockwise spiral manner.

Return an array with the elements in the order of their appearance when printed
in a spiral manner.

Example 1:
    Input: matrix = [[1, 2, 3], [4 ,5 ,6], [7, 8, 9]]
    Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
    Explanation:
        The elements in the spiral order are 1, 2, 3 -> 6, 9 -> 8, 7 -> 4, 5

Example 2:
    Input: matrix = [[1, 2, 3, 4], [5, 6, 7, 8]]
    Output: [1, 2, 3, 4, 8, 7, 6, 5]
    Explanation:
        The elements in the spiral order are 1, 2, 3, 4 -> 8, 7, 6, 5

Constraints:
    m == matrix.length
    n == matrix[i].length
    1 <= m, n <= 100
    -100 <= matrix[i][j] <= 100
"""

from typing import List

# =====================================================
# Optimal:
# Approach: Four boundary pointers that shrink after each edge.
# Pattern: For a perimeter-first traversal, peel one layer at a time.


class Solution:
    """
    Steps:
    - Initialize four variables top as 0, left as 0, bottom as TotalRow - 1,
      right as TotalColumn - 1.
    - Iterate till top is less than or equal to bottom and left less than or
      equal to right
    - For moving left to right use a loop(say i) and add the elements. Increment
      top by 1.
    - For moving top to bottom use another loop and add the elements in answer.
      Decrement right by 1.
    - If top is less than or equal to bottom then for moving right to left use
      another loop and add the elements in answer. Decrement bottom by 1.
    - If left is less than or equal to right the for moving bottom to top take
      another loop and add the elements in answer. Increment left by 1. Lastly,
      return the answer.

    Related: Rotate matrix by 90 degrees and Set Matrix Zeroes.
    """

    # Function to print matrix in spiral manner
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ans = []

        # Number of rows
        n = len(matrix)

        # Number of columns
        m = len(matrix[0])

        # Initialize pointers for traversal
        top, left = 0, 0
        bottom, right = n - 1, m - 1

        # Traverse the matrix in spiral order
        while top <= bottom and left <= right:
            # Traverse from left to right
            for i in range(left, right + 1):
                ans.append(matrix[top][i])
            top += 1

            # Traverse from top to bottom
            for i in range(top, bottom + 1):
                ans.append(matrix[i][right])
            right -= 1

            # Traverse from right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    ans.append(matrix[bottom][i])
                bottom -= 1

            # Traverse from bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    ans.append(matrix[i][left])
                left += 1

        # Return the ans
        return ans

# TC: O(N×M), as all the elements are being traversed once and there are a total
#     of N×M elements ( M elements in each row and a total of N rows), so the
#     time complexity will be O(N×M).
# SC: O(1) as extra space to store answer is not considered.
