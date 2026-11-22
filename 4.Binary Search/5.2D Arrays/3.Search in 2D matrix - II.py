"""
Search in 2D matrix - II

Given a 2D array matrix where each row is sorted in ascending order from left to
right and each column is sorted in ascending order from top to bottom, write an
efficient algorithm to search for a specific integer target in the matrix.

Example 1:
    Input: matrix = [ [1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24], [18, 21, 23, 26, 30] ], target = 5
    Output: True
    Explanation:
        The target 5 exists in the matrix in the index (1,1)

Example 2:
    Input: matrix= [ [1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24], [18, 21, 23, 26, 30] ], target = 20
    Output: False
    Explanation:
        The target 20 does not exist in the matrix.

Constraints:
    n == matrix.length
    m == matrix[i].length
    1 <= n, m <= 300
    -10^9 <= matrix[i][j] <= 10^9
    All the integers in each row are sorted in ascending order.
    All the integers in each column are sorted in ascending order.
    -10^9 <= target <= 10^9

Worked example:
    1. Search [[1, 4, 7], [2, 5, 8], [3, 6, 9]] for 6. Start at the top-right
       value 7.
    2. Move left to 4, then down past 5 to 6. The search succeeds.

Source: https://takeuforward.org/practice/dsa/search-in-2d-matrix-ii
"""

# =====================================================
# Better:
# Approach: Binary-search each sorted row.
# Pattern: Each row is searchable even when the flattened matrix is unsorted.


class SolutionBetter:
    """
    Steps:
    - Perform a normal binary search in every row.
    - Stop if any row contains the target.

    Related: Search in a 2D Matrix.
    """

    # Helper function to perform binary search
    def binarySearch(self, nums, target):
        n = len(nums)
        low, high = 0, n - 1

        # Perform the steps:
        while low <= high:
            mid = (low + high) // 2

            # Return true if target is found
            if nums[mid] == target:
                return True
            elif target > nums[mid]:
                low = mid + 1
            else:
                high = mid - 1

        # Return false if target not found
        return False

    # Function to search for a given target in matrix
    def searchMatrix(self, matrix, target):
        n = len(matrix)
        m = len(matrix[0])

        # Traverse through each row
        for i in range(n):

            # Check if target is
            # present in the current row
            flag = self.binarySearch(matrix[i], target)

            if flag:
                return True

        # Return false if target is not found
        return False

# TC: O(n log(m + 1)).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Staircase search from the top-right corner.
# Pattern: Row and column order let each corner comparison remove a line.


class Solution:
    """
    Steps:
    - If the current value is too large, move left to eliminate its column.
    - If it is too small, move down to eliminate its row.

    Related: Search in a 2D Matrix.
    """


    # Function to search for a given target in matrix
    def searchMatrix(self, matrix, target):
        n = len(matrix)
        m = len(matrix[0])

        # Initialize the row and col
        row, col = 0, m - 1

        # Traverse the matrix from (0, m-1):
        while row < n and col >= 0:

            # Return true if target is found
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                row += 1
            else:
                col -= 1

        # Return false if target not found
        return False

# TC: O(n + m).
# SC: O(1).
