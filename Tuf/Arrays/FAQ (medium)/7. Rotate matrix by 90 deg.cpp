Rotate matrix by 90 deg


Given an N * N 2D integer matrix, rotate the matrix by 90 degrees clockwise.

The rotation must be done in place, meaning the input 2D matrix must be modified directly.


Example 1

Input: matrix = [
    [1, 2, 3], 
    [4, 5, 6], 
    [7, 8, 9]
    ]

Output: matrix = [
    [7, 4, 1], 
    [8, 5, 2], 
    [9, 6, 3]
    ]

Example 2

Input: matrix = [
    [0, 1, 1, 2], 
    [2, 0, 3, 1], 
    [4, 5, 0, 5], 
    [5, 6, 7, 0]
    ]

Output: matrix = [
    [5, 4, 2, 0], 
    [6, 5, 0, 1], 
    [7, 0, 3, 1], 
    [0, 5, 1, 2]
    ]


Constraints

    n == matrix.length.
    n == matrix[i].length.
    1 <= n <= 100.
    -10^4 <= matrix[i][j] <= 10^4


==================================================


Brute:

Approach: nested for loops and formula.

class Solution {
public:
    void rotateMatrix(vector<vector<int>>& matrix) {
        
        int n = matrix.size();

        vector<vector<int>> temp(n,vector<int>(n,0));

        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                temp[j][n-i-1] = matrix[i][j];
            }
        }


        for(int i=0;i<temp.size();i++){
            for(int j=0;j<temp[0].size();j++){
                matrix[i][j]=temp[i][j];
            }
        }
    }
};


matrix

      j=0  j=1  j=2
      ----------------
i=0 |  1    2    3
i=1 |  4    5    6
i=2 |  7    8    9

n = 3

n - i - 1 = 2 - i

i=0, j=0


temp[0][3-0-1]
temp[0][2] = matrix[0][0] = 1

temp

0 0 1
0 0 0
0 0 0

------

i=0, j=1

      j=0  j=1  j=2
      ----------------
i=0 |  1    2    3
i=1 |  4    5    6
i=2 |  7    8    9

temp[1][2] = matrix[0][1] = 2

temp

0 0 1
0 0 2
0 0 0


TC: O(N^2)
    - 2 nested for loops

SC: O(N^2)
    - Extra space for temp matrix


==================================================


Optimal:

Approach: nested for loops, no extra space


class Solution {
   public:
    void rotateMatrix(vector<vector<int>>& matrix) {
        int n = matrix.size();

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                swap(matrix[i][j], matrix[j][i]);
            }
        }

        for (int i = 0; i < n; i++) {
            reverse(matrix[i].begin(), matrix[i].end());
        }
    }
};



TC: O(N^2)
    - 2 nested for loops

SC: O(1)
    - Constant space
