Search in 2D matrix - II


Given a 2D array matrix where each row is sorted in ascending
order from left to right and each column is sorted in ascending
order from top to bottom, write an efficient algorithm to search for a specific integer target in the matrix.


Example 1

    Input: matrix = [ 
        [ 1,  4,  7, 11, 15],
        [ 2,  5,  8, 12, 19],
        [ 3,  6,  9, 16, 22],
        [10, 13, 14, 17, 24],
        [18, 21, 23, 26, 30]
    ], target = 5

    Output: True
    Explanation: The target 5 exists in the matrix in the index (1,1)

Example 2

    Input: matrix= [ 
        [ 1,  4,  7, 11, 15],
        ------------------
        [ 2,  5,  8, 12,  |  19],
        [ 3,  6,  9, 16,  |  22],
        [10, 13, 14, 17,  |  24],
        [18, 21, 23, 26,  |  30]
    ], 
    target = 20

    Output: False
    Explanation: The target 20 does not exist in the matrix.


Constraints

  n == matrix.length
  m == matrix[i].length
  1 <= n, m <= 300
  -10^9 <= matrix[i][j] <= 10^9
  All the integers in each row are sorted in ascending order.
  All the integers in each column are sorted in ascending order.
  -10^9 <= target <= 10^9

------------------------------------------------------------------------------------------



Better:

Approach: Binary Search on each row

class Solution {
private:

    bool binarySearch(vector<int>& nums, int target) {
        int n = nums.size(); 
        int low = 0, high = n - 1;


        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] == target) return true;
            else if (target > nums[mid]) low = mid + 1;
            else high = mid - 1;
        }

        return false;
    }
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int n = matrix.size();
        int m = matrix[0].size();
        
        for (int i = 0; i < n; i++) {
            
            bool flag =  binarySearch(matrix[i], target);
            
            if (flag) return true;
        }
        return false; 
    }
};


TC: O(N*logM)

    - N: number of rows
    - logM: binary search on each row

SC: O(1)


------------------------------------------------------------------------------------------

Optimal : 

Approach : Binary Search 




class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int n = matrix.size();
        int m = matrix[0].size();
        

        int row = 0, col = m - 1;

        while (row < n && col >= 0) {
            
            if (matrix[row][col] == target) return true;
            else if (matrix[row][col] < target) row++;  // if the element is smaller than the target, then the target cannot be in the current row, so we move to the next row
            else col--;  // if the element is greater than the target, then the target cannot be in the current column, so we move to the previous column
        }

        return false;
    }
};


    Input: matrix= [ 
        [ 1,  4,  7, 11, 15],
        ------------------
        [ 2,  5,  8, 12,  |  19],
        [ 3,  6,  9, 16,  |  22],
        [10, 13, 14, 17,  |  24],
        [18, 21, 23, 26,  |  30]
    ], 
    target = 20