Matrix Median


Given a 2D array matrix that is row-wise sorted.
The task is to find the median of the given matrix.


Example 1

    Input: matrix=[ 
        [1, 4, 9], 
        [2, 5, 6], 
        [3, 7, 8] 
    ] 
    Output: 5

    Explanation: If we find the linear sorted array, 
    the array becomes 1 2 3 4 5 6 7 8 9. So, median = 5

Example 2

    Input: matrix=[ 
        [1, 3, 8], 
        [2, 3, 4], 
        [1, 2, 5] 
    ] 
    Output: 3

    Explanation: If we find the linear sorted array,
    the array becomes 1 1 2 2 3 3 4 5 8. So, median = 3

Constraints

  N==matrix.size
  M==matrix[0].size
  1 <= N, M <= 10^5
  1 <= N*M <= 10^6
  1 <= matrix[i] <= 10^9
 N*M is odd



------------------------------------------------------------------------------------------

Brute:

Approach: flatten 2D array and sort


class Solution {
public:

    int findMedian(vector<vector<int>>& matrix) {

        vector<int> flattened;
        for (auto& row : matrix) {
            for (int val : row) {
                flattened.push_back(val);
            }
        }

        sort(flattened.begin(), flattened.end());

        int n = flattened.size();
        return flattened[n / 2];
    }
};


TC: O(N*M * log(N*M))

    - N*M : number of elements in the matrix
    - log(N*M) : sorting the flattened array

SC: O(N*M)

    - N*M : size of the flattened array


------------------------------------------------------------------------------------------

Optimal:

Approach: Binary Search on the range of the matrix


Take away : 
- similar to BS on Answers
- important NOTE : here we are not eleminating the search space by checking the mid element, bcz we dont know if the element is present in the matrix or not

class Solution {
private:
    
    int upperBound(vector<int>& arr, int x, int m) {
        int low = 0, high = m - 1;
        int ans = m; 
        while (low <= high) {
            int mid = (low + high) / 2;

            if (arr[mid] > x) {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1; 
            }
        }
        return ans; 
    }

    int countSmallEqual(vector<vector<int>>& matrix, int n, int m, int x) {
        int cnt = 0;
        for (int i = 0; i < n; i++) {
            cnt += upperBound(matrix[i], x, m); 
        }
        return cnt; 
    }

public:
    int findMedian(vector<vector<int>>& matrix) {
        int n = matrix.size(); 
        int m = matrix[0].size(); 
        
        int low = INT_MAX, high = INT_MIN;

        for (int i = 0; i < n; i++) {
            low = min(low, matrix[i][0]);
            high = max(high, matrix[i][m - 1]);
        }

        int req = (n * m) / 2;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            int smallEqual = countSmallEqual(matrix, n, m, mid);

            if (smallEqual <= req) low = mid + 1;
            else high = mid - 1;
        }

        return low; 
    }
};