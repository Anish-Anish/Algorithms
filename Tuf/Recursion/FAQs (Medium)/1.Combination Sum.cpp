Combination Sum


Provided with a goal integer target and an array of unique integer candidates,
provide a list of all possible combinations of candidates in which the selected
numbers add up to the target.

The combinations can be returned in any order.

A candidate may be selected from the pool an infinite number of times.
There are two distinct combinations if the frequency of at least one of the
selected figures differs.

The test cases are created so that, for the given input, there are
fewer than 150 possible combinations that add up to the target.

If there is no possible subsequences then return empty vector.


Example 1

    Input : candidates = [2, 3, 5, 4] , target = 7

    Output : [ [2, 2, 3] , [3, 4] , [5, 2] ]

    Explanation :

    2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used multiple times.
    5 and 2 are candidates, and 5 + 2 = 7.
    3 and 4 are candidates, and 3 + 4 = 7.

    There are total three combinations.

Example 2

    Input : candidates = [2], target = 1

    Output : []

    Explanation : There is no way we can choose the candidates to sum up to target.



Constraints

    1 <= candidates.length <= 30
    2 <= candidates[i] <= 40
    All elements of candidates are distinct.
    1 <= target <= 40

--------------------------------------------------------------------------------


class Solution {
   private:
    void helper(int index, vector<int>& nums, vector<int>& list,
                vector<vector<int>>& ans, int n, int sum) {
        if (sum == 0) {
            ans.push_back(list);
            return;
        }

        if (sum < 0 || index == n) return;

        list.push_back(nums[index]);
        helper(index, nums, list, ans, n, sum - nums[index]);  // V Imp index + 1 will move to next element, but this stay in teh same ele to pick it multiple times
        list.pop_back();
        helper(index + 1, nums, list, ans, n, sum);
    }

   public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        int n = candidates.size();

        vector<vector<int>> ans;

        vector<int> list;

        helper(0, candidates, list, ans, n, target);

        return ans;
    }
};