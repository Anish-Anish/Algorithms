Find Peak Element - II

Given a 0-indexed n x m matrix mat where no two adjacent cells are equal,
find any peak element mat[i][j] and return the array [i, j].A peak element in a 2D grid
is an element that is strictly greater than all of its adjacent neighbours
to the left, right, top, and bottom.

Assume that the entire matrix is surrounded by an outer perimeter with the value -1 in each cell.
Note: As there can be many peak values, 1 is given as output
if the returned index is a peak number, otherwise 0.


Example 1

    Input: mat=[
        [10, 20, 15], 
        [21, 30, 14], 
        [7,  16, 32]
    ]
    Output: [1, 1]

    Explanation: The value at index [1, 1] is 30, which is a peak element 
    because all its neighbours are smaller or equal to it. 
    Similarly, {2, 2} can also be picked as a peak.

Example 2

    Input: mat=[
        [10, 7], 
        [11, 17]
    ]
    Output : [1, 1]

    Explanation:The value at index [1, 1] is 17, 
    which is the only peak element because all its neighbours are smaller or equal to it.

--------------------------------------------------------------------------------------------

Optimal :

Approach : Binary Search on Columns

    class Solution {
public:
  int maxElement(vector<vector<int>> &arr, int col) {
    int n = arr.size();
    int max_val = INT_MIN;
    int index = -1;

    for (int i = 0; i < n; i++) {
      if (arr[i][col] > max_val) {
        max_val = arr[i][col];
        index = i;
      }
    }
    return index;
  }
--------------------
    mid col
      ↓
    [ 20 ]
    [ 30 ]  ← maxElement so return the index of it.
    [ 16 ]
--------------------

vector<int> findPeakGrid(vector<vector<int>> &arr) {
    int n = arr.size();
    int m = arr[0].size();

    int low = 0;
    int high = m - 1;

    while (low <= high) {
      int mid = (low + high) / 2; // mid column

      int row = maxElement(arr, mid); // send mid column and getting the row index of
                                // the maximum element in that column

      int left = mid - 1 >= 0 ? arr[row][mid - 1] : INT_MIN; // left element to mid

      int right = mid + 1 < m ? arr[row][mid + 1] : INT_MIN; // right element to mid

      if (arr[row][mid] > left && arr[row][mid] > right) {
        return {row, mid};
      } else if (left > arr[row][mid]) {
        high = mid - 1;
      } else {
        low = mid + 1;
      }
    }

    return {-1, -1};
  }
};

TC : O(N *logM)

     -
     N : number of rows -
         logM : binary search on columns

                SC : O(1)
