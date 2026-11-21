Subsets I

Given an array nums of n integers.
Return array of sum of all subsets of the array nums.

Output can be returned in any order.


Example 1

    Input : nums = [2, 3]

    Output : [0, 2, 3, 5]

    Explanation :
    When no elements is taken then Sum = 0.
    When only 2 is taken then Sum = 2.
    When only 3 is taken then Sum = 3.
    When element 2 and 3 are taken then sum = 2+3 = 5.

Example 2

    Input : nums = [5, 2, 1]
    Output : [0, 1, 2, 3, 5, 6, 7, 8]

    Explanation :
    When no elements is taken then Sum = 0.
    When only 5 is taken then Sum = 5.
    When only 2 is taken then Sum = 2.
    When only 1 is taken then Sum = 1.
    When element 2 and 1 are taken then sum = 2+1 = 3.

Constraints

1 <= n <= 15
0 <= nums[i] <= 104
------------------------------------------------------------------------------------------------------



class Solution {
   private:
    void helper(int index, vector<int>& nums, int sum, vector<int>& ans,
                int n) {
        if (index == n) {
            ans.push_back(sum);
            return;
        }

        helper(index + 1, nums, sum + nums[index], ans, n);

        helper(index + 1, nums, sum, ans, n);
    }

   public:
    vector<int> subsetSums(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans;

        helper(0, nums, 0, ans, n);

        return ans;
    }
};

