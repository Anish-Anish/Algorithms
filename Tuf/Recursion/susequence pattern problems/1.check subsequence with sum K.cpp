Check if there exists a subsequence with sum K

Given an array nums and an integer k.
Return true if there exist subsequences such that the sum of all elements in subsequences is equal to k else false.

Example 1

    Input : nums = [1, 2, 3, 4, 5] , k = 8
    Output : Yes

    Explanation : The subsequences like [1, 2, 5] , [1, 3, 4] , [3, 5] sum up to 8.

Example 2

    Input : nums = [4, 3, 9, 2] , k = 10
    Output : No

    Explanation : No subsequence can sum up to 10.


Constraints

1 <= nums.length <= 20
1 <= nums[i] <= 100
1 <= k <= 2000

----------------------------------------------------------------------------------------------------------------------------


class Solution {
   private:
    bool helper(int index, vector<int>& nums, int n, int sum) {
        if (sum == 0) {
            return true;
        }

        if (index == n) return false;

        bool path1, path2;
        path1 = helper(index + 1, nums, n, sum - nums[index]);
        path2 = helper(index + 1, nums, n, sum);

        return path1 || path2;
    }

   public:
    bool checkSubsequenceSum(vector<int>& nums, int k) {
        int n = nums.size();

        return helper(0, nums, n, k);
    }
};