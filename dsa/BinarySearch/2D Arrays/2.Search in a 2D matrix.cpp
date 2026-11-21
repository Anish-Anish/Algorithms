Search in a 2D matrix


Given a 2-D array mat where the elements of each row are sorted
in non-decreasing order, and the first element of a row is greater
than the last element of the previous row (if it exists), and an integer target,
determine if the target exists in the given mat or not.


Example 1

    Input: mat = [ 
        [1,  2,  3,  4], 
        [5,  6,  7,  8], 
        [9, 10, 11, 12] 
    ], 
    target = 8
    Output: True

    Explanation: The target = 8 exists in the 'mat' at index (1, 3).

Example 2

    Input: mat = [ 
        [1,  2,  4], 
        [6,  7,  8], 
        [9, 10, 34] 
    ], 
    target = 78
    Output: False

    Explanation: The target = 78 does not exist in the 'mat'. Therefore in the output, we see 'false'.


Constraints

  n == mat.length
  m == mat[i].length
  1 <= m, n <= 100
  -10^4 <= mat[i][j], target <= 10^4

------------------------------------------------------------------------------------

Brute:

Approach: linear search 

class Solution {
public:
    bool searchMatrix(vector<vector<int>>& mat, int target) {
        if (mat.empty() || mat[0].empty()) {
            return false;
        }
        
        int n = mat.size();    
        int m = mat[0].size(); 
        
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (mat[i][j] == target) {
                    return true; 
                }
            }
        }
        
        return false; 
    }
};


TC: O(N*M)

SC: O(1)

------------------------------------------------------------------------------------

Better:

Approach: Binary Search on each row

class Solution {
private:
    bool binarySearch(vector<int>& mat, int target) {
        int n = mat.size(); 
        int low = 0, high = n - 1;

        while (low <= high) {
            int mid = (low + high) / 2;
            
            if (mat[mid] == target) return true;
            else if (target > mat[mid]) low = mid + 1;
            else high = mid - 1;
        }
        return false;
    }
public:
    bool searchMatrix(vector<vector<int>>& mat, int target) {
        int n = mat.size();
        int m = mat[0].size();

        for (int i = 0; i < n; i++) {
            
            if (mat[i][0] <= target && target <= mat[i][m - 1]) {
                return binarySearch(mat[i], target);
            }
        }
        return false; 
    }
};



TC: O(N*logM)

    - N: number of rows
    - logM: binary search on each row

SC: O(1)

------------------------------------------------------------------------------------

Optimal : 

Aproach : Binary Search on 1D array


class Solution {
public:
    bool searchMatrix(vector<vector<int>>& mat, int target) {
        int n = mat.size();
        int m = mat[0].size();

        int low = 0, high = n * m - 1;  // ---> High value is changed this is also imp
        
        while (low <= high) {
            int mid = (low + high) / 2;
                
            int row = mid / m, col = mid % m;   
            // Important this is the formula to convert 1D to 2D, note : m is the number of columns
                
            if (mat[row][col] == target) return true;
            else if (mat[row][col] < target) low = mid + 1;
            else high = mid - 1;
        }
        return false; 
    }
};