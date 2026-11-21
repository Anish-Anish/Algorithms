Count all subsequences with sum K


Given an array nums and an integer k.
Return the number of non-empty subsequences of nums such that the sum of all elements in the subsequence is equal to k.


Example 1

    Input : nums = [4, 9, 2, 5, 1] , k = 10
    Output : 2

    Explanation : The possible subsets with sum k are [9, 1] , [4, 5, 1].

Example 2

    Input : nums = [4, 2, 10, 5, 1, 3] , k = 5
    Output : 3

    Explanation : The possible subsets with sum k are [4, 1] , [2, 3] , [5].


Constraints

1 <= nums.length <= 20
1 <= nums[i] <= 100
1 <= k <= 2000

================================================================================



class Solution {
   private:
    int helper(int index, vector<int>& nums, int n, int sum) {
        if (sum == 0) {
            return 1;
        }

        if (index == n) return 0;

        int path1, path2;
        path1 = helper(index + 1, nums, n, sum - nums[index]);
        path2 = helper(index + 1, nums, n, sum);

        return path1 + path2;
    }

   public:
    int countSubsequenceWithTargetSum(vector<int>& nums, int k) {
        int n = nums.size();

        return helper(0, nums, n, k);
    }
};





