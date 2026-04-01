Koko eating bananas

A monkey is given n piles of bananas, where the 'ith' pile has nums[i] bananas. 
An integer h represents the total time in hours to eat all the bananas.


Each hour, the monkey chooses a non-empty pile of bananas and eats k bananas. 
If the pile contains fewer than k bananas, the monkey eats all the bananas in that pile 
and does not consume any more bananas in that hour.

Determine the minimum number of bananas the monkey must eat per hour to finish all the bananas within h hours.


Example 1

    Input: n = 4, nums = [7, 15, 6, 3], h = 8

    Output: 5

    Explanation: If Koko eats 5 bananas/hr, he will take 2, 3, 2, 1 hour to eat the piles accordingly. 
    So, he will take 8 hours to complete all the piles.  

Example 2

    Input: n = 5, nums = [25, 12, 8, 14, 19], h = 5

    Output: 25

    Explanation: If Koko eats 25 bananas/hr, he will take 1, 1, 1, 1, and 1 hour to eat the piles accordingly. 
    So, he will take 5 hours to complete all the piles.


Constraints

  1 <= n <= 10^4
  n <= h <= 10^9
  1 <= nums[i] <= 10^9

------------------------------------------------------------------

Brute:

Approach: Linear search 

arr = [3, 6, 7, 11]     hour = 8

we need to find per hour eating rate 
how many banana koko needs to eat per hour to meet the condition 

class Solution {
private:
    int findMax(vector<int> &v) {
        int maxi = INT_MIN;
        int n = v.size();
        
        for (int i = 0; i < n; i++) {
            maxi = max(maxi, v[i]);
        }
        return maxi;
    }

    long long calculateTotalHours(vector<int> &v, int no_of_bns) {
        long long totalH = 0;
        int n = v.size();
        
        for (int i = 0; i < n; i++) {
            totalH += ceil((double)(v[i]) / (double)(no_of_bns));
        }
        return totalH;
    }

public:
    int minimumRateToEatBananas(vector<int> nums, int h) {
        int maxi = findMax(nums);

        for (int i = 1; i <= maxi; i++) {
            long long reqTime = calculateTotalHours(nums, i);
            if (reqTime <= (long long)h) {
                return i;
            }
        }

        return maxi;
    }
};


TC: O(maxi * n)

SC: O(1)


---------------------------------------------------------------------------------

Optimal:

Approach: Binary Search 


class Solution {
private:

    int findMax(vector<int>& nums) {
        int maxi = INT_MIN;
        int n = nums.size();
        
        for (int i = 0; i < n; i++) {
            maxi = max(maxi, nums[i]);
        }
        return maxi;
    }


    long long calculateTotalHours(vector<int>& nums, int no_of_bns) {
        long long totalH = 0;
        int n = nums.size();
        
        for (int i = 0; i < n; i++) {
            totalH += ceil((double) nums[i] / (double) no_of_bns);
        }
        return totalH;
    }       

public:
    int minimumRateToEatBananas(vector<int>& nums, int h) {
        int low = 1, high = findMax(nums);
        while (low <= high) {
            int mid = (low + high) / 2;
            long long totalH = calculateTotalHours(nums, mid);
            if (totalH <= h) {
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return low;
    }
};


TC: O(log(maxi) * n)

SC : O(1)