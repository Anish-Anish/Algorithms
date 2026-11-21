"""
Pascal's Triangle I

Given two integers r and c, return the value at the rth row and cth column
(1-indexed) in a Pascal's Triangle.

In Pascal's triangle:

The first row contains a single element 1.
Each row has one more element than the previous row.
Every row starts and ends with 1.

For all interior elements (i.e., not at the ends), the value at position (r, c)
is computed as the sum of the two elements directly above it from the previous
row:

Pascal[r][c]=Pascal[r−1][c−1]+Pascal[r−1][c]

where indexing is 1-based

Example 1:
    Input: r = 4, c = 2
    Output: 3
    Explanation:
        The Pascal's Triangle is as follows:
        1
        1 1
        1 2 1
        1 3 3 1
        ....
        Thus, value at row 4 and column 2 = 3

Example 2:
    Input: r = 5, c = 3
    Output: 6
    Explanation:
        The Pascal's Triangle is as follows:
        1
        1 1
        1 2 1
        1 3 3 1
        1 4 6 4 1
        ....
        Thus, value at row 5 and column 3 = 6

Constraints:
    1 <= r, c <= 30
    c <= r
    All values will fit inside a 32-bit integer.
"""

# =====================================================
# Optimal:
# Approach: Compute one binomial coefficient with a product formula.
# Pattern: A single Pascal entry is C(row - 1, col - 1).


class Solution:
    """
    Steps:
    - Identify the given row and column position in Pascal's Triangle.
    - Compute the binomial coefficient nCr using the formula nCr = n! / (r! *
      (n-r)!).
    - Optimize the calculation by selecting the smaller value between r and
      (n-r) to minimize iterations.
    - Initialize the result as 1. Iterate through the range, updating the result
      using multiplication and division to prevent overflow.
    - Return the computed nCr, which represents the value at the specified
      position in Pascal's Triangle.

    Related: Pascal's Triangle III and Pascal's Triangle II.
    """

    # Function to print the element in rth row and cth column
    def pascalTriangleI(self, r, c):
        return self.nCr(r - 1, c - 1)

    # Function to calculate nCr
    def nCr(self, n, r):
        # Choose the smaller value for lesser iterations
        if r > n - r:
            r = n - r

        # base case
        if r == 1:
            return n

        res = 1  # to store the result

        # Calculate nCr using iterative method avoiding overflow
        for i in range(r):
            res = res * (n - i)
            res = res // (i + 1)

        return res  # return the result

# TC: O(C), where C is the column number. This is because the loop in the nCr
#     function runs for a total of C times, where C can be as large as N/2.
# SC: O(1), as no extra space is used.
