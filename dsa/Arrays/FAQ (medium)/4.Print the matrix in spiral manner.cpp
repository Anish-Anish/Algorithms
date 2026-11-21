Print the matrix in spiral manner

Given an M * N matrix, print the elements in a clockwise spiral manner.



Return an array with the elements in the order of their appearance when printed in a spiral manner.


Example 1

Input: matrix = [[1, 2, 3], [4 ,5 ,6], [7, 8, 9]]

Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

Explanation:

The elements in the spiral order are 1, 2, 3 -> 6, 9 -> 8, 7 -> 4, 5

Example 2

Input: matrix = [[1, 2, 3, 4], [5, 6, 7, 8]]

Output: [1, 2, 3, 4, 8, 7, 6, 5]

Explanation:

The elements in the spiral order are 1, 2, 3, 4 -> 8, 7, 6, 5

Example 3

Input: matrix = [[1, 2], [3, 4], [5, 6], [7, 8]]

Output:

[1, 2, 4, 6, 8, 7, 5, 3]
Constraints

m == matrix.length
n == matrix[i].length
1 <= m, n <= 100
-100 <= matrix[i][j] <= 100


======================================================

Brute:
Approach: simulation using boundaries

class Solution {
   public:
    vector<int> spiralOrder(vector<vector<int>>& mat) {
        int n = mat.size();
        int m = mat[0].size();

        int top = 0, left = 0;
        int right = m - 1;
        int bottom = n - 1;

        vector<int> ans;

        while (top <= bottom && right >= left) {
            for (int i = left; i <= right; i++) {
                ans.push_back(mat[top][i]);
            }
            top++;

            for (int i = top; i <= bottom; i++) {
                ans.push_back(mat[i][right]);
            }
            right--;

            if (bottom >= top) {
                for (int i = right; i >= left; i--) {
                    ans.push_back(mat[bottom][i]);
                }
                bottom--;
            }

            if (left <= right) {
                for (int i = bottom; i >= top; i--) {
                    ans.push_back(mat[i][left]);
                }
                left++;
            }
        }

        return ans;
    }
};

Steps:
1. Initialize four pointers: top, bottom, left, and right 
2. top = 0, bottom = n-1, left = 0, right = m-1
   - n rows 
   - m columns

    top                    right      
    -----------------------------
    |   |   |   |   |   |   |   |
    -----------------------------
    |   |                   |   |
    -----------------------------
    |   |                   |   |
    -----------------------------
    |   |   |   |   |   |   |   |
    -----------------------------
    left                   bottom

    bottom >= top
    left <= right
3. Traverse the matrix in a spiral manner using the four pointers
4. Update the pointers after each traversal to move inward      

TC:
    - O(m*n) for traversing all elements of the matrix
SC:
    - O(1) no extra space except for the result array
