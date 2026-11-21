"""
Pascal's Triangle II

Given an integer r, return all the values in the rth row (1-indexed) in Pascal's
Triangle in correct order.

In Pascal's triangle:

The first row has one element with a value of 1.
Each row has one more element in it than its previous row.
The value of each element is equal to the sum of the elements directly above it
when arranged in a triangle format.

Example 1:
    Input: r = 4
    Output: [1, 3, 3, 1]
    Explanation:
        The Pascal's Triangle is as follows:
        1
        1 1
        1 2 1
        1 3 3 1
        ....
        Thus the 4th row is [1, 3, 3, 1]

Example 2:
    Input: r = 5
    Output: [1, 4, 6, 4, 1]
    Explanation:
        The Pascal's Triangle is as follows:
        1
        1 1
        1 2 1
        1 3 3 1
        1 4 6 4 1
        ....
        Thus the 5th row is [1, 4, 6, 4, 1]

Constraints:
    1 <= r <= 30
    All values will fit inside a 32-bit integer.
"""

# =====================================================
# Optimal:
# Approach: Generate adjacent binomial coefficients by recurrence.
# Pattern: For a full row, derive each entry from the one before it.


class Solution:
    """
    Steps:
    - Initialize the list with a size equal to the given row number.
    - Set the first element of the row to 1, as the first element in every row
      of Pascal's Triangle is always 1.
    - Iterate through the row to compute each value using the above formula.
    - Return the computed row as the final result.

    Related: Pascal's Triangle III and Pascal's Triangle I.
    """

    # Function to return the rth row of Pascal's triangle
    def pascalTriangleII(self, r):
        ans = [0] * r  # to store the answer

        # Set the first element of the row as 1
        ans[0] = 1

        # Compute each element in the rth row
        for i in range(1, r):
            ans[i] = (ans[i-1] * (r - i)) // i

        return ans  # return the result

# TC: O(R), where R is the given row number.
#     A simple loop is used that runs R times and performs constant-time
#     operations in each iteration, resulting in a linear time complexity.
# SC: O(1), as no extra space is used.
#     Note that if the space used to return the row is considered, the space
#     complexity will be O(R) as the space used to store the row is proportional
#     to the row number.
