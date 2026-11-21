Kadane's Algorithm

Given an integer array nums, find the subarray with the largest sum and 
return the sum of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1

    Input: nums = [2, 3, 5, -2, 7, -4]
    Output: 15

    Explanation: The subarray from index 0 to index 4 has the largest sum = 15


Example 2

    Input: nums = [-2, -3, -7, -2, -10, -4]
    Output: -2

    Explanation: The element on index 0 or index 3 make up the largest sum when taken as a subarray


Example 3

    Input: nums = [-1, 2, 3, -1, 2, -6, 5]
    Output: 6


Constraints

    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4



=======================================================

Brute:

Approach: nested for loops


class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        
        int maxi = INT_MIN; 

        for (int i = 0; i < nums.size(); i++) {
            
            for (int j = i; j < nums.size(); j++) {
                
                int sum = 0; 

                for (int k = i; k <= j; k++) {
                    sum += nums[k];
                }

                maxi = max(maxi, sum);
                
            }
        }
        
        return maxi; 
    }
};


TC:
    - O(n^3)

SC:
    - O(1)


=======================================================

Better:

Approach: prefix sum


 class Solution {
   public:
    int maxSubArray(vector<int>& nums) {
        int n = nums.size();

        int maxi = INT_MIN;

        for (int i = 0; i < n; i++) {
            int ans = 0;
            for (int j = i; j < n; j++) {
                ans += nums[j];
                maxi = max(maxi, ans);
            }
        }

        return maxi;
    }
};


TC:
    - O(n^2)

SC:
    - O(1)

========================================================

Optimal:

Approach : * * Kadane's Algorithm * *

class Solution {
   public:
    int maxSubArray(vector<int>& nums) {
        int n = nums.size();

        int maxi = INT_MIN;

        int sum = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];

            if (sum > maxi) {
                maxi = sum;
            }

            if (sum < 0) {
                sum = 0;
            }
        }

        return maxi;
    }
};


arr[] = {2, 3, 5, -2, 7, -4}

maxi = INT_MIN 

sum = 0

TC:
    - O(n)

SC:
    - O(1)



============================================

Follow-up:

-- Interviewer may ask for returning the subarray that give max sum -- 

class Solution {
   public:
    int maxSubArray(vector<int>& nums) {
        int n = nums.size();

        int maxi = INT_MIN;

        int sum = 0;
        int ans_start = -1;
        int ans_end = -1;

        int start =0;
        for (int i = 0; i < n; i++) {
            if (sum == 0) start = i;            // tracking the start index

            sum += nums[i];

            if (sum > maxi) {
                ans_start = start;              // updating the start index       
                ans_end = i;                    // updating the end index   
                maxi = sum;
            }

            if (sum < 0) {
                sum = 0;
            }
        }

        return maxi;
    }
};





TC:  same tc 

SC: same sc


