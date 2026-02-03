1458. Max Dot Product of Two Subsequences

Given two arrays nums1 and nums2.
Return the maximum dot product between non-empty subsequences of nums1 and nums2 with the same length.
A subsequence of a array is a new array which is formed from the original array by deleting some (can be none)
 of the characters without disturbing the relative positions of the remaining characters. (ie, [2,3,5] is a subsequence
     of [1,2,3,4,5] while [1,5,3] is not).

 

Example 1:
    Input: nums1 = [2,1,-2,5], nums2 = [3,0,-6]
    Output: 18
    Explanation: Take subsequence [2,-2] from nums1 and subsequence [3,-6] from nums2.
    Their dot product is (2*3 + (-2)*(-6)) = 18.

Example 2:

    Input: nums1 = [3,-2], nums2 = [2,-6,7]
    Output: 21
    Explanation: Take subsequence [3] from nums1 and subsequence [7] from nums2.
    Their dot product is (3*7) = 21.

Example 3:

    Input: nums1 = [-1,-1], nums2 = [1,1]
    Output: -1
    Explanation: Take subsequence [-1] from nums1 and subsequence [1] from nums2.
    Their dot product is -1.
 

Constraints:

    1 <= nums1.length, nums2.length <= 500
    -1000 <= nums1[i], nums2[i] <= 1000

=======================================================


#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> nums1, nums2;
    vector<vector<int>> memo;
    int n, m;
    const int NEG_INF = -1e9;

    int dp(int i, int j) {
        if (i == n || j == m)
            return NEG_INF;

        if (memo[i][j] != INT_MIN)
            return memo[i][j];

        int take = nums1[i] * nums2[j];

        int res = max({
            take + dp(i + 1, j + 1), // take both and continue
            take,                   // take and end here
            dp(i + 1, j),            // skip nums1[i]
            dp(i, j + 1)             // skip nums2[j]
        });

        return memo[i][j] = res;
    }

    int maxDotProduct(vector<int>& a, vector<int>& b) {
        nums1 = a;
        nums2 = b;
        n = nums1.size();
        m = nums2.size();

        memo.assign(n, vector<int>(m, INT_MIN));
        return dp(0, 0);
    }
};


Steps:
1. Define a recursive function `dp(i, j)` that computes the maximum dot product starting from indices i in nums1 and j in nums2.
2. Use memoization to store already computed results for pairs (i, j).
3. In the `dp` function, consider four scenarios:
   - Taking both nums1[i] and nums2[j] and continuing to the next indices.
   - Taking nums1[i] and nums2[j] and ending the subsequence here.
   - Skipping nums1[i] and moving to the next index in nums1.
   - Skipping nums2[j] and moving to the next index in nums2.4. Return the maximum result from these scenarios.
5. Initialize the memoization table and call the `dp` function from the start of both arrays.


TC:
    - O(n * m), where n and m are the lengths of nums1 and nums2 respectively, due to memoization.
Sc:
    - O(n * m) for the memoization table.