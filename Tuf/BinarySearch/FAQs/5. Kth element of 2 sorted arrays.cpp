Kth element of 2 sorted arrays

Given two sorted arrays a and b of size m and n respectively.
Find the kth element of the final sorted array.


Example 1

    Input: a = [2, 3, 6, 7, 9], b = [1, 4, 8, 10], k = 5
    Output: 6

    Explanation: The final sorted array would be [1, 2, 3, 4, 6, 7, 8, 9, 10]. 
    The 5th element of this array is 6.

Example 2

    Input: a = [100, 112, 256, 349, 770], b = [72, 86, 113, 119, 265, 445, 892], k = 7
    Output: 256

    Explanation: Final sorted array is - 
    [72, 86, 100, 112, 113, 119, 256, 265, 349, 445, 770, 892], 7th element of this array is 256.


Constraints

1 <= m, n <= 10^4
0 <= arr1[i[, arr2[i] < 10^9
1 <= k <= m+n


--------------------------------------------------------------------------------------------------


Optimal:

Approach : 

class Solution {
public:
    int kthElement(vector<int>& a, vector<int>& b, int k) {
        int m = a.size();
        int n = b.size();

        if (m > n) {
            // Swap a and b
            return kthElement(b, a, k); 
        }
        
        int left = k; 

        int low = max(0, k - n), high = min(k, m);
        while (low <= high) {
            int mid1 = (low + high) >> 1;
            int mid2 = left - mid1;
            int l1 = (mid1 > 0) ? a[mid1 - 1] : INT_MIN;
            int l2 = (mid2 > 0) ? b[mid2 - 1] : INT_MIN;
            int r1 = (mid1 < m) ? a[mid1] : INT_MAX;
            int r2 = (mid2 < n) ? b[mid2] : INT_MAX;

            if (l1 <= r2 && l2 <= r1) {
                return max(l1, l2);
            } 
            else if (l1 > r2) {
                high = mid1 - 1;
            } 
            else {
                low = mid1 + 1;
            }
        }
        
        return -1;
    }
};


TC: O(log(min(N, M)))
SC: O(1)