Combination Sum - II


Given collection of candidate numbers (candidates) and a integer target.
Find all unique combinations in candidates where the sum is equal to the target.
There can only be one usage of each number in the candidates combination and
return the answer in sorted order.

e.g : The combination [1, 1, 2] and [1, 2, 1] are not unique.


Example 1

    Input : candidates = [2, 1, 2, 7, 6, 1, 5] , target = 8

    Output : [ [1, 1, 6] , [1, 2, 5] , [1, 7] , [2, 6] ]

    Explanation : The combinations sum up to target are

    1 + 1 + 6 => 8.
    1 + 2 + 5 => 8.
    1 + 7 => 8.
    2 + 6 => 8.

Example 2

    Input : candidates = [2, 5, 2, 1, 2] , target = 5
    Output : [ [1, 2, 2] , [5] ]

    Explanation : The combinations sum up to target are
    1 + 2 + 2 => 5.
    5 => 5.

Constraints

1 <= candidates.length <= 100
1 <= candidates[i] <= 50
1 <= target <= 30

--------------------------------------------------------------------------------




class Solution {
   private:
    void helper(int index, vector<int>& list, vector<vector<int>>& ans,
                vector<int>& nums, int target, int n) {
        if (target == 0) {
            ans.push_back(list);
            return;
        }

        if (target < 0 || index == n) return;

        list.push_back(nums[index]);

        helper(index + 1, list, ans, nums, target - nums[index], n); // in this prob we no need to keep same ele again.

        list.pop_back();

        for (int i = index + 1; i < n; i++) {
            if (nums[i] != nums[index]) {
                helper(i, list, ans, nums, target, n); // skip duplicates and move to next ele. i,e: index, here 'i' is the next ele.
                break;
            }
        }
    }

   public:
    vector<vector<int>> combinationSum2(vector<int>& nums, int target) {
        int n = nums.size();
        vector<vector<int>> ans;
        vector<int> list;

        sort(nums.begin(), nums.end());
        helper(0, list, ans, nums, target, n);

        return ans;
    }
};