Power Set


Given an array of integers nums of unique elements.
Return all possible subsets (power set) of the array.

Do not include the duplicates in the answer.


Example 1

    Input : nums = [1, 2, 3]
    Output : [ [ ] , [1] , [2] , [1, 2] , [3] , [1, 3] , [2, 3] , [1, 2 ,3] ]

Example 2

    Input : nums = [1, 2]
    Output : [ [ ] , [1] , [2] , [1,2] ]

Constraints

    1 <= nums.length <= 10
    -10 <= nums[i] <= 10

---------------------------------------------------------------------------------


class Solution {
   private:
    void helper(int index, vector<int>& nums, vector<int>& list,
        vector<vector<int>>& ans, int n) {
            
        if (index == n) {
            ans.push_back(list);
            return;
        }

        list.push_back(nums[index]);
        helper(index + 1, nums, list, ans, n);

        list.pop_back();
        helper(index + 1, nums, list, ans, n);
    }

   public:
    vector<vector<int>> powerSet(vector<int>& nums) {
        vector<vector<int>> ans;
        vector<int> list;
        int n = nums.size();

        helper(0, nums, list, ans, n);

        return ans;
    }
};


TC: O(2^N * N)
    
SC: O(N)
