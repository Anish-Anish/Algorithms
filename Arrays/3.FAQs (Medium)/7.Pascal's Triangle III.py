"""
Pascal's Triangle III

Given an integer n, return the first n (1-Indexed) rows of Pascal's triangle.

In Pascal's triangle:

The first row has one element with a value of 1.
Each row has one more element in it than its previous row.
The value of each element is equal to the sum of the elements directly above it
when arranged in a triangle format.

Example 1:
    Input: n = 4
    Output: [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
    Explanation:
        The Pascal's Triangle is as follows:
        1
        1 1
        1 2 1
        1 3 3 1
        1st Row has its value set to 1.
        All other cells take their value as the sum of the values directly above
        them

Example 2:
    Input: n = 5
    Output: [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    Explanation:
        The Pascal's Triangle is as follows:
        1
        1 1
        1 2 1
        1 3 3 1
        1 4 6 4 1
        1st Row has its value set to 1.
        All other cells take their value as the sum of the values directly above
        them

Constraints:
    1 <= n <= 30
    All values will fit inside a 32-bit integer.
"""

# =====================================================
# Optimal:
# Approach: Generate each row using the binomial recurrence.
# Pattern: For the whole triangle, reuse the same row generator.


class Solution:
    """
    Steps:
    - Create a 2D list to hold the values of Pascal's Triangle.
    - For each row i from 1 to n, create a list to hold the values of the
      current row.
    - Generate the row i using the method discussed in Pascal's triangle-II.
    - Append the current row to the triangle. Once all rows are computed, return
      the triangle.

    Related: Pascal's Triangle II and Pascal's Triangle I.
    """

    # Function to generate a single row of Pascal's Triangle
    def generateRow(self, row):
        ans = 1
        ansRow = []

        # Inserting the 1st element
        ansRow.append(1)

        # Calculate the rest of the elements
        for col in range(1, row):
            ans = ans * (row - col)
            ans = ans // col
            ansRow.append(ans)

        return ansRow  # Return the computed row

    # Function to generate Pascal's Triangle up to n rows
    def pascalTriangleIII(self, n):
        pascalTriangle = []

        # Compute the entire Pascal's Triangle
        for row in range(1, n + 1):
            pascalTriangle.append(self.generateRow(row))

        # return the pascalTriangle
        return pascalTriangle

# TC: O(N2), generating each row takes linear time relative to its size, and
#     there are N rows, leading to a total time complexity of O(N2).
# SC: O(N2), storing the entire Pascal's Triangle requires space proportional to
#     the sum of the first N natural numbers, resulting in O(N2) space
#     complexity.
