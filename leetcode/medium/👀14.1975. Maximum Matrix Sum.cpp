1975. Maximum Matrix Sum

You are given an n x n integer matrix. You can do the following operation any number of times:

Choose any two adjacent elements of matrix and multiply each of them by -1.
Two elements are considered adjacent if and only if they share a border.

Your goal is to maximize the summation of the matrix's elements. Return the maximum sum of the matrix's elements using the operation mentioned above.

 

Example 1:
----------------
|  1   |  -1   |
----------------
| -1   |   1   |
----------------
Input: matrix = [[1,-1],[-1,1]]
Output: 4

Explanation: We can follow the following steps to reach sum equals 4:
- Multiply the 2 elements in the first row by -1.
- Multiply the 2 elements in the first column by -1.

Example 2:

----------------------
|  1   |   2   |  3  |
----------------------
| -1   |  -2   | -3  |
----------------------
|  1   |   2   |  3  |
----------------------

Input: matrix = [[1,2,3],[-1,-2,-3],[1,2,3]]
Output: 16
Explanation: We can follow the following step to reach sum equals 16:
- Multiply the 2 last elements in the second row by -1.
 

Constraints:

n == matrix.length == matrix[i].length
2 <= n <= 250
-105 <= matrix[i][j] <= 105




==============================================

class Solution {
public:
    long maxMatrixSum(vector<vector<int>>& matrix) {
        int n = matrix.size();
        int negatives = 0;
        int minAbsValue = INT_MAX;
        long totalSum = 0;

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int val = matrix[i][j];
                totalSum += abs(val);
                minAbsValue = min(minAbsValue, abs(val));
                if (val < 0) negatives++;
            }
        }

        if (negatives % 2 == 0)
            return totalSum;

        return totalSum - 2L * minAbsValue;
    }
};


steps:
1. Initialize variables to count negative numbers, track the minimum absolute value, and accumulate the total
    sum of absolute values.
2. Traverse the matrix to update these variables.
3. If the count of negative numbers is even, return the total sum.
4. If the count is odd, subtract twice the minimum absolute value from the total sum and return it.


TC:
  - O(n^2) for traversing the matrix of size n x n
SC:
  - O(1) constant space for variables used