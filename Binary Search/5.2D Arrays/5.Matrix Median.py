"""
Matrix Median

Given a 2D array matrix that is row-wise sorted. The task is to find the median
of the given matrix.

Example 1:
    Input: matrix=[ [1, 4, 9], [2, 5, 6], [3, 7, 8] ]
    Output: 5
    Explanation:
        If we find the linear sorted array, the array becomes 1 2 3 4 5 6 7 8 9.
        So, median = 5

Example 2:
    Input: matrix=[ [1, 3, 8], [2, 3, 4], [1, 2, 5] ]
    Output: 3
    Explanation:
        If we find the linear sorted array, the array becomes 1 1 2 2 3 3 4 5 8.
        So, median = 3

Constraints:
    N==matrix.size
    M==matrix[0].size
    1 <= N, M <= 10^5
    1 <= N*M <= 10^6
    1 <= matrix[i] <= 10^9
    N*M is odd

Worked example:
    1. For rows [1, 3, 5], [2, 6, 9], and [3, 6, 9], the median is the fifth
       value.
    2. Four values are at most 4, while five are at most 5. The median is 5.

Source: https://takeuforward.org/practice/dsa/matrix-median
"""

# =====================================================
# Brute:
# Approach: Collect all cells, sort them, and select the middle.
# Pattern: Flattening is a baseline when extra memory is acceptable.


class SolutionBrute:
    """
    Steps:
    - Append all row values into one list and sort it.
    - Return the value at the middle index.

    Related: Find row with maximum 1's.
    """

    def findMedian(self, matrix):
        # Step 1: Flatten the matrix into a single list
        flattened = []
        for row in matrix:
            flattened.extend(row)

        # Step 2: Sort the flattened list
        flattened.sort()

        # Step 3: Return the middle element
        n = len(flattened)
        return flattened[n // 2]

# TC: O(n * m log(n * m + 1)).
# SC: O(n * m).

# =====================================================
# Optimal:
# Approach: Binary search on values with a per-row upper-bound count.
# Pattern: The number of cells <= x never decreases as x increases.


class Solution:
    """
    Steps:
    - For a trial value, sum the number of entries <= it across sorted rows.
    - Find the smallest value whose count passes the middle index.

    Related: Find row with maximum 1's.
    """

    # Function to find the upper bound of an element in a row
    def upperBound(self, arr, x, m):
        low, high = 0, m - 1
        ans = m

        # Apply binary search
        while low <= high:
            mid = (low + high) // 2

            # If arr[mid] > x, it can be a possible upper bound
            if arr[mid] > x:
                ans = mid
                # Look for smaller bound on the left
                high = mid - 1
            else:
                low = mid + 1

        return ans

    # Function to count how many elements in matrix are less than or equal to x
    def countSmallEqual(self, matrix, n, m, x):
        cnt = 0
        for i in range(n):
            cnt += self.upperBound(matrix[i], x, m)
        return cnt

    # Function to find the median in the matrix
    def findMedian(self, matrix):
        n, m = len(matrix), len(matrix[0])
        low, high = float('inf'), float('-inf')

        # Find the minimum and maximum values
        for i in range(n):
            low = min(low, matrix[i][0])
            high = max(high, matrix[i][m - 1])

        req = (n * m) // 2

        # Binary search to find the median
        while low <= high:
            mid = (low + high) // 2

            smallEqual = self.countSmallEqual(matrix, n, m, mid)

            if smallEqual <= req:
                low = mid + 1
            else:
                high = mid - 1

        return low

# TC: O(n log(m + 1) log(value range + 1)).
# SC: O(1).
