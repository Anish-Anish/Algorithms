Subsets II


Given an integer array nums, which can have duplicate entries, provide the power set.
Duplicate subsets cannot exist in the solution set. Return the answer in any sequence.


Example 1

    Input : nums = [1, 2, 2]
    Output : [ [ ] , [1] , [1, 2] , [1, 2, 2] , [2] , [2, 2] ]

Example 2

    Input : nums = [1, 2]
    Output : [ [ ], [1] , [2] , [1, 2] ]



Constraints

1 <= nums.length <= 10
-10 <= nums[i] <= 10

------------------------------------------------------------------------------------------------------


class Solution {
private:
    void helper(int index, vector<int>& list, vector<vector<int>>& ans,
                vector<int>& nums, int n) {
        if (index == n) {
            ans.push_back(list);
            return;
        }

        if (index == n) return;

        list.push_back(nums[index]);

        helper(index + 1, list, ans, nums, n);

        list.pop_back();

        for (int i = index + 1; i < n; i++) {
            if (nums[i] != nums[index]) {
                helper(i, list, ans, nums, n);
                return;
            }
        }
        helper(n, list, ans, nums, n);  // [1,1,1] above loop never run, to break the iteration we using here.

    }
public:
    vector<vector<int> > subsetsWithDup(vector<int>& nums) {
       int n = nums.size();
        vector<vector<int>> ans;
        vector<int> list;

        sort(nums.begin(), nums.end());
        helper(0, list, ans, nums, n);

        return ans;
    }
};