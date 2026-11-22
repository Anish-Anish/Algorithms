"""
Search in a 2D Matrix

Given a 2-D array mat where the elements of each row are sorted in
non-decreasing order, and the first element of a row is greater than the last
element of the previous row (if it exists), and an integer target, determine if
the target exists in the given mat or not.

Example 1:
    Input: mat = [ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12] ], target = 8
    Output: True
    Explanation:
        The target = 8 exists in the 'mat' at index (1, 3).

Example 2:
    Input: mat = [ [1, 2, 4], [6, 7, 8], [9, 10, 34] ], target = 78
    Output: False
    Explanation:
        The target = 78 does not exist in the 'mat'. Therefore in the output, we
        see 'false'.

Constraints:
    n == mat.length
    m == mat[i].length
    1 <= m, n <= 100
    -10^4 <= mat[i][j], target <= 10^4

Worked example:
    1. In [[1, 3, 5], [7, 9, 11]], search for 9 using virtual indices 0 through
       5.
    2. The first midpoint is index 2, value 5. Move right to index 4, where 9 is
       found.

Source: https://takeuforward.org/practice/dsa/search-in-a-2d-matrix
"""

# =====================================================
# Brute:
# Approach: Linear scan through each row and column.
# Pattern: A direct matrix scan needs no ordering assumption.


class SolutionBrute:
    """
    Steps:
    - Visit cells row by row.
    - Return true on a match or false after the full scan.

    Related: Search in 2D matrix - II.
    """


    def searchMatrix(self, mat, target):
        # Check if the matrix is empty
        if not mat or not mat[0]:
            return False

        n = len(mat)
        m = len(mat[0])

        # Traverse the matrix
        for i in range(n):
            for j in range(m):
                if mat[i][j] == target:
                    # Return true if target is found
                    return True

        # Return false if target is not found
        return False

# TC: O(n * m).
# SC: O(1).

# =====================================================
# Better:
# Approach: Scan row ranges, then binary-search the matching row.
# Pattern: Disjoint row value ranges identify the one candidate row.


class SolutionBetter:
    """
    Steps:
    - Check whether the target lies between each row's first and last values.
    - Run binary search in the row whose range can contain it.

    Related: Search in 2D matrix - II.
    """


    # Function to perform binary search
    def binarySearch(self, nums, target):
        n = len(nums)
        low, high = 0, n - 1

        # Perform binary search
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
    def searchMatrix(self, mat, target):
        n = len(mat)
        m = len(mat[0])

        for i in range(n):

            # Check if there is a possibility that
            # the target can be found in current row
            if mat[i][0] <= target <= mat[i][m - 1]:

                # Return result fetched
                # from helper function
                return self.binarySearch(mat[i], target)

        # Return false if target is not found
        return False

# TC: O(n + log m).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search on virtual flattened indices.
# Pattern: Row-to-row ordering makes the matrix one logical sorted array.


class Solution:
    """
    Steps:
    - Treat the matrix as a single interval of flattened indices.
    - Map a midpoint to its cell with division and remainder, then compare.

    Related: Search in 2D matrix - II.
    """

    # Function to search for a given target in matrix
    def searchMatrix(self, mat, target):
        n = len(mat)
        m = len(mat[0])

        low, high = 0, n * m - 1

        # Perform binary search
        while low <= high:
            mid = (low + high) // 2

            # Calculate the row and column
            row = mid // m
            col = mid % m

            # If target is found return true
            if mat[row][col] == target:
                return True
            elif mat[row][col] < target:
                low = mid + 1
            else:
                high = mid - 1

        # Return false if target is not found
        return False

# TC: O(log(n * m + 1)).
# SC: O(1).
