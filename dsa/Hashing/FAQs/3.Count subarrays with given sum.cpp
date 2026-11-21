Count subarrays with given sum


Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.


Example 1

    Input: nums = [1, 1, 1], k = 2
    Output: 2
    Explanation: In the given array [1, 1, 1], there are two subarrays that sum up to 2: [1, 1] and [1, 1]. Hence, the output is 2.

Example 2

    Input: nums = [1, 2, 3], k = 3
    Output: 2
    Explanation: In the given array [1, 2, 3], there are two subarrays that sum up to 3: [1, 2] and [3]. Hence, the output is 2.

Example 3

    Input: nums = [3, 1, 2, 4], k = 6
    Output: 2


Constraints

   1 <= nums.length <= 105
   -1000 <= nums[i] <= 1000
   -107 <= k <= 107


==============================================================================

Brute:

Approach: 3 for loop


int subarraySum(vector<int> &nums, int k)
    {
        int n = nums.size();
       
        int cnt = 0;

        for (int i = 0; i < n; i++) {
            
            for (int j = i; j < n; j++) {

                int sum = 0;
                for (int K = i; K <= j; K++)
                    sum += nums[K];

                if (sum == k)
                    cnt++;
            }
        }
        return cnt;
    }

TC: O(N^3)
SC: O(1)


====================================================================


Better:

Approach : 2 for loop

int subarraySum(vector<int> &nums, int k)
    {
        int n = nums.size(); 
        int count = 0;

        for (int startIndex = 0; startIndex < n; startIndex++) { 
            int currentSum = 0;
                
            for (int endIndex = startIndex; endIndex < n; endIndex++) { 
                currentSum += nums[endIndex];

                if (currentSum == k)
                    count++;
            }
        }
        return count;
    }


TC: O(N^2)
SC: O(1)


====================================================================


Optimal:

Approach : prefix sum + Hashing


class Solution {
   public:
    int subarraySum(vector<int> &nums, int k) {
        int n = nums.size();

        map<int, int> mp;

        mp[0] = 1;

        int pre_sum = 0;
        int count = 0;

        for (int i = 0; i < n; i++) {
            pre_sum += nums[i];

            int remove = pre_sum - k;
            count += mp[remove];

            mp[pre_sum] += 1;
        }

        return count;
    }
};


TC: O(N)
SC: O(N)


