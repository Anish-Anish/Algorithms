"""
Find Peak Element - II

Given a 0-indexed n x m matrix mat where no two adjacent cells are equal, find
any peak element mat[i][j] and return the array [i, j]. A peak element in a 2D
grid is an element that is strictly greater than all of its adjacent neighbours
to the left, right, top, and bottom.

Assume that the entire matrix is surrounded by an outer perimeter with the value
-1 in each cell.

Note: As there can be many peak values, 1 is given as output if the returned
index is a peak number, otherwise 0.

Example 1:
    Input: mat=[[10, 20, 15], [21, 30, 14], [7, 16, 32]]
    Output: [1, 1]
    Explanation:
        The value at index [1, 1] is 30, which is a peak element because all its
        neighbours are smaller or equal to it. Similarly, {2, 2} can also be
        picked as a peak.

Example 2:
    Input: mat=[[10, 7], [11, 17]]
    Output: [1, 1]
    Explanation:
        The value at index [1, 1] is 17, which is the only peak element because
        all its neighbours are smaller or equal to it.

Constraints:
    n == mat.length
    m == mat[i].length
    1 <= m, n <= 500
    1 <= mat[i][j] <= 10^5
    No two adjacent cells are equal

Worked example:
    1. For rows [1, 4, 3], [2, 9, 5], and [6, 7, 8], scan the middle column.
    2. Its maximum, 9, also beats its horizontal neighbors 2 and 5. Return [1,
       1].

Source: https://takeuforward.org/practice/dsa/find-peak-element-ii
"""

# =====================================================
# Solution:
# Approach: Binary-search columns and scan each chosen column for its max.
# Pattern: A column maximum already beats its vertical neighbors.


class Solution:
    """
    Steps:
    - Find the row holding the midpoint column's largest value.
    - Return it if horizontal neighbors are smaller, or search toward the larger
      one.

    Related: Find peak element.
    """

    # Helper function to find the index of the row
    # with the maximum element in a given column
    def maxElement(self, arr, col):
        n = len(arr)
        max_val = float('-inf')
        index = -1

        # Iterate through each row to find the
        # maximum element in the specified column
        for i in range(n):
            if arr[i][col] > max_val:
                max_val = arr[i][col]
                index = i

        # Return the index
        return index

    # Function to find a peak element in
    # the 2D matrix using binary search
    def findPeakGrid(self, arr):
        n = len(arr)
        m = len(arr[0])

        # Initialize the lower bound for
        # and upper bound for binary search
        low = 0
        high = m - 1

        # Perform binary search on columns
        while low <= high:
            mid = (low + high) // 2

            # Find the index of the row with the
            # maximum element in the middle column
            row = self.maxElement(arr, mid)

            # Determine the elements to left and
            # right of middle element in the found row
            left = arr[row][mid - 1] if mid - 1 >= 0 else float('-inf')
            right = arr[row][mid + 1] if mid + 1 < m else float('-inf')

            # Check if the middle element
            # is greater than its neighbors
            if arr[row][mid] > left and arr[row][mid] > right:
                return [row, mid]
            elif left > arr[row][mid]:
                high = mid - 1
            else:
                low = mid + 1

        # Return [-1, -1] if no peak element is found
        return [-1, -1]

# TC: O(n log(m + 1)).
# SC: O(1).
