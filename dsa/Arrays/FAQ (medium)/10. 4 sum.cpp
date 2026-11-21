4 sum

Given an integer array nums and an integer target. Return all quadruplets [nums[a], nums[b], nums[c], nums[d]] such that:
a, b, c, d are all distinct valid indices of nums.

nums[a] + nums[b] + nums[c] + nums[d] == target.

Notice that the solution set must not contain duplicate quadruplets. One element can be a part of multiple quadruplets.
The output and the quadruplets can be returned in any order.


Example 1

    Input: nums = [1, -2, 3, 5, 7, 9], target = 7
    Output: [[-2, 1, 3, 5]]

    Explanation: nums[1] + nums[0] + nums[2] + nums[3] = 7


Example 2

    Input: nums = [7, -7, 1, 2, 14, 3], target = 9
    Output: []

    Explanation: No quadruplets are present which add upto 9

Constraints

1 <= nums.length <= 200
-10^4 <= nums[i] <= 10^4
-10^4 <= target <= 10^4

=======================================================


Brute:

Approach: nested for loops


class Solution {
   public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();

        set<vector<int>> st;

        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    for (int l = k + 1; l < n; l++) {
                        long long sum = nums[i] + nums[j] + nums[k] + nums[l];

                        if (sum == target) {
                            vector<int> temp = {nums[i], nums[j], nums[k], nums[l]};

                            sort(temp.begin(), temp.end());
                            st.insert(temp);
                        }
                    }
                }
            }
        }

        vector<vector<int>> ans(st.begin(), st.end());
        return ans;
    }
};


TC: O(N^4 * log(no. of quadruplets))
    - 4 nested for loops + for insertion in set

SC: O(N)
    - Extra space for set



=======================================================




* * whey we are inserting only some values which is inside the range of 

j and k (for 3 sum) & k and l (for 4 sum) * *

cases needs to be noted for 2 sum, 3 sum, 4 sum 

given condition : [ i != j != k != l ]

[ 1, 2, -1, -2, 2, 0, -1 ]

  i      j         k      


nums[l] = target - (nums[i] + nums[j] + nums[k]);
        = 0 - 0 
        = 0

now l and k are same, but as per the condition i != j != k != l




Better:

Approach: Hashmap


class Solution {
   public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();

        set<vector<int>> st;

        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                set<long long> hashset;
                for (int k = j + 1; k < n; k++) {
                    long long sum = nums[i] + nums[j];
                    sum += nums[k];
                    long long fourth = target - sum;

                    if (hashset.find(fourth) != hashset.end()) {
                        vector<int> temp = {nums[i], nums[j], nums[k],
                                            static_cast<int>(fourth)};

                        sort(temp.begin(), temp.end());
                        st.insert(temp);
                    }

                    hashset.insert(nums[k]);
                }
            }
        }

        vector<vector<int>> ans(st.begin(), st.end());
        return ans;
    }
};


TC: O(N^3 * log(no. of quadruplets))
    - 3 nested for loops + for insertion in set

SC: O(N)
   - Extra space for set


=========================================================


Optimal:

Approach: Sorting + 2 pointers


class Solution {
   public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        vector<vector<int>> ans;

        int n = nums.size();

        sort(nums.begin(), nums.end());

        for (int i = 0; i < n; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;

            for (int j = i + 1; j < n; j++) {
                if (j > i + 1 && nums[j] == nums[j - 1]) continue;

                int k = j + 1;
                int l = n - 1;

                while (k < l) {
                    long long sum = nums[i] + nums[j] + nums[k] + nums[l];

                    if (sum == target) {
                        vector<int> temp = {nums[i], nums[j], nums[k], nums[l]};
                        ans.push_back(temp);

                        k++;
                        l--;
                        while (k < l && nums[k] == nums[k - 1]) k++;
                        while (k < l && nums[l] == nums[l + 1]) l--;
                    } else if (sum < target) {
                        k++;
                    } else {
                        l--;
                    }
                }
            }
        }

        return ans;
    }
};


TC: O(NlogN) + O(N^3)   ~ O(N^3)
    - sorting + 2 nested for loops

SC: O(1)
    - Constant space


