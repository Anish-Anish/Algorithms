Minimum Size subarray


Given an array of positive integers nums and a positive integer target,
return the minimal length of a subarray whose sum is greater than or equal to target.
If there is no such subarray, return 0 instead.

 

Example 1:

Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.
Example 2:

Input: target = 4, nums = [1,4,4]
Output: 1
Example 3:

Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
 

Constraints:

1 <= target <= 10^9
1 <= nums.length <= 10^5

------------------------------------------------------------------------------------------


better :

Approach : BS

bool check(int k, vector<int>& nums, int target) {
    int sum = 0;

    // first window
    for (int i = 0; i < k; i++) {
        sum += nums[i];
    }
    if (sum >= target) return true;

    // slide
    for (int i = k; i < nums.size(); i++) {
        sum += nums[i] - nums[i - k];
        if (sum >= target) return true;
    }

    return false;
}


int minSubArrayLen(int target, vector<int>& nums) {
    int n = nums.size();
    int low = 1, high = n;
    int ans = 0;

    while (low <= high) {
        int mid = (low + high) / 2;

        if (check(mid, nums, target)) {
            ans = mid;
            high = mid - 1; // try smaller
        } else {
            low = mid + 1;
        }
    }

    return ans;
}


TC: O(N*logN)

SC: O(1)


------------------------------------------------------------------------------


Optimal:

Approach: Sliding window



============================================================================================================================
============================================================================================================================
============================================================================================================================
============================================================================================================================
============================================================================================================================


300. Longest Increasing Subsequence

Given an integer array nums, return the length of the longest strictly increasing subsequence.

 

Example 1:

Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.
Example 2:

Input: nums = [0,1,0,3,2,3]
Output: 4
Example 3:

Input: nums = [7,7,7,7,7,7,7]
Output: 1
 

Constraints:

1 <= nums.length <= 2500
-10^4 <= nums[i] <= 10^4


----------------------------------------------------------------------------

optimal:

Approach: BS lower bound


class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
    vector<int> tails;

    for (int x : nums) {
        auto it = lower_bound(tails.begin(), tails.end(), x);

        if (it == tails.end()) {
            tails.push_back(x);
        } else {
            *it = x;
        }
    }

    return tails.size();
}
};