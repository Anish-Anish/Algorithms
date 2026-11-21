3 Sum

Given an integer array nums. Return all triplets such that:

i != j, i != k, and j != k
nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.
One element can be a part of multiple triplets.
The output and the triplets can be returned in any order.


Example 1

    Input: nums = [2, -2, 0, 3, -3, 5]
    Output: [[-2, 0, 2], [-3, -2, 5], [-3, 0, 3]]

    Explanation:
    nums[1] + nums[2] + nums[0] = 0
    nums[4] + nums[1] + nums[5] = 0
    nums[4] + nums[2] + nums[3] = 0


Example 2
    Input: nums = [2, -1, -1, 3, -1]
    Output: [[-1, -1, 2]]

    Explanation:
    nums[1] + nums[2] + nums[0] = 0

    Note that we have used two -1s as they are separate elements with different indexes
    But we have not used the -1 at index 4 as that would create a duplicate triplet


Example 3

    Input: nums = [8, -6, 5, 4]
    Output: []

   (Give answer with the output and triplets sorted in ascending order)

Constraints

    1 <= nums.length <= 3000
    -10^4 <= nums[i] <= 10^4


=======================================================

Brute:

Approach: nested for loops

class Solution {
   public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();

        set<vector<int>> triplet;

        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    if (nums[i] + nums[j] + nums[k] == 0) {
                        vector<int> temp = {nums[i], nums[j], nums[k]};
                        sort(temp.begin(), temp.end());
                        triplet.insert(temp);
                    }
                }
            }
        }

        vector<vector<int>> ans(triplet.begin(), triplet.end());

        return ans;
    }
};



TC:
    O(N^3 * log(no. of triplets)) 
    - 3 nested for loops + for insertion in set

SC:
    O(N)
    - Extra space for set


=======================================================



* * whey we are inserting in hash map only some values which is inside the range of 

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
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();

        set<vector<int>> triplets;

        for (int i = 0; i < n; i++) {
            set<int> hs;

            for (int j = i + 1; j < n; j++) {

                int third = -(nums[i] + nums[j]);

                if (hs.find(third) != hs.end()) {
                    vector<int> temp = {nums[i], nums[j], third};

                    sort(temp.begin(), temp.end());
                    triplets.insert(temp);
                }

                hs.insert(nums[j]);
            }
        }

        vector<vector<int>> ans(triplets.begin(), triplets.end());
        return ans;
    }
};


Steps:

    1. sort the array
    2. fix the first element
    3. use 2 pointers to find the other 2 elements
    4. if the sum of the 3 elements is 0, add them to the set
    5. if the sum is less than 0, move the left pointer to the right
    6. if the sum is greater than 0, move the right pointer to the left
    7. return the set


TC:
    - O(N2 x log(no. of unique triplets))
    - 2 nested for loops + for insertion in set

SC:
    - O(2 x no. of the unique triplets) + O(N)
    - Extra space for set + extra space for hs


=======================================================

Optimal:

Approach: Sorting + 3 pointers -> unlike 2 pointers they asked to return all pairs.


class Solution {
   public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();

        sort(nums.begin(), nums.end());

        vector<vector<int>> triplets;

        for (int i = 0; i < n; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;

            int j = i + 1;
            int k = n - 1;

            while (j < k) {
                int sum = nums[i] + nums[j] + nums[k];

                if (sum < 0) {
                    j++;
                } else if (sum > 0) {
                    k--;
                } else {
                    vector<int> temp = {nums[i], nums[j], nums[k]};

                    triplets.push_back(temp);

                    j++;
                    k--;

                    while (j < k && nums[j] == nums[j - 1]) j++;

                    while (j < k && nums[k] == nums[k + 1]) k--;
                }
            }
        }
  
        vector<vector<int>> ans(triplets.begin(), triplets.end());
        return ans;
    }
};





TC: O(NlogN) + O(N^2)   ~ O(N^2)

    - sorting + the pointer i, is running for approximately N times. 
    And both the pointers j and k combined can run for approximately N times 
    including the operation of skipping duplicates. 

SC: O(1)
    - Constant space