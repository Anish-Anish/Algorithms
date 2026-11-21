Majority Element-II


Given an integer array nums of size n. Return all elements which appear more than n/3 times in the array. 
The output can be returned in any order.

Example 1

    Input: nums = [1, 2, 1, 1, 3, 2]
    Output: [1]

    Explanation: Here, n / 3 = 6 / 3 = 2.
    Therefore the elements appearing 3 or more times is : [1]


Example 2

    Input: nums = [1, 2, 1, 1, 3, 2, 2]
    Output: [1, 2]

    Explanation: Here, n / 3 = 7 / 3 = 2.

    Therefore the elements appearing 3 or more times is : [1, 2]

Constraints

    n == nums.length.
    2 <= n <= 105
    -10^4 <= nums[i] <= 10^4

=======================================================


Brute:

Approach: for loop + count


class Solution {
   public:
    vector<int> majorityElementTwo(vector<int>& nums) {
        int n = nums.size();

        vector<int> ans;

        for (int i = 0; i < n; i++) {
            if (ans.empty() || ans[0] != nums[i]) {
                int count = 0;
                for (int j = 0; j < n; j++) {
                    if (nums[i] == nums[j]) {
                        count++;
                    }
                }

                if (count > (n / 3)) {
                    ans.push_back(nums[i]);
                }
            }

            if (ans.size() == 2) break;
        }

        return ans;
    }
};


Tc : O(N^2)
    - outer loop: O(N)
    - inner loop: O(N)

Sc : O(1)


=======================================================


Better:

Approach: HashMap


class Solution {
   public:
    vector<int> majorityElementTwo(vector<int>& nums) {
        int n = nums.size();

        int mini_requried = ((n) / 3) + 1;

        map<int, int> mpp;
        vector<int> ans;

        for (int i = 0; i < n; i++) {
            mpp[nums[i]]++;

            if (mpp[nums[i]] == mini_requried) {
                ans.push_back(nums[i]);
            }
        }

        return ans;
    }
};



steps:
    - iterate through map and check if frequency is >= mini required count
    - if yes, add to answer


TC: O(N log N) + O(N) = O(N log N)
    - O(log N) for map operations -> inserting N elements into map takes O(N log N) time
    - O(N) for iteration

SC: O(N) 
    - for map storage


=======================================================

Optimal:

Approach: Extended Boyer-Moore Voting Algorithm

* * * there is possibility of 2 elements which is more than n/3 times * * *
* * * bcz it is n/3, so 2 elements possible   * * *
* * * in 1st case it was n/2 so only 1 element possible * * *

class Solution {
   public:
    vector<int> majorityElement(vector<int>& nums) {
        int n = nums.size();

        int count1 = 0, count2 = 0;
        int ele1 = 0, ele2 = 0;

        int mini_required = (n / 3) + 1;
        vector<int> ans;

        for (int i = 0; i < n; i++) {
            if (count1 == 0 && nums[i] != ele2) {
                count1 = 1;
                ele1 = nums[i];
            } else if (count2 == 0 && nums[i] != ele1) {
                count2 = 1;
                ele2 = nums[i];
            } else if (nums[i] == ele1)
                count1++;
            else if (nums[i] == ele2)
                count2++;
            else {
                count1--;
                count2--;
            }
        }

        count1 = 0;
        count2 = 0;

        for (int i = 0; i < n; i++) {
            if (nums[i] == ele1) count1++;
            if (nums[i] == ele2) count2++;
        }

        if (count1 >= mini_required) ans.push_back(ele1);
        if (count2 >= mini_required && ele1 != ele2) ans.push_back(ele2);  // important: 
        // to avoid duplicates [0,0] case but ouput they need may be [0]

        return ans;
    }
};


Steps:
    - same like majority element I but with 2 candidates
    - extend the algorithm to maintain two candidates instead of one

TC: O(N) + O(N)
    - O(N) is to calculate the counts
    - O(N) is to verify the counts

SC: O(1)

