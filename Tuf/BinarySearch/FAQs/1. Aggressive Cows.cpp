Aggressive Cows


Given an array nums of size n, which denotes the positions of stalls, and an integer k,
which denotes the number of aggressive cows, assign stalls to k cows such that the minimum
distance between any two cows is the maximum possible.
Find the maximum possible minimum distance.

Example 1

    Input:  k = 4, nums = [0, 3, 4, 7, 10, 9]
    Output: 3

    Explanation:

    The maximum possible minimum distance between any two cows will be 3 when 4 cows 
    are placed at positions [0, 3, 7, 10]. Here the distances between cows 
    are 3, 4, and 3 respectively.
    In no manner can we increase the minimum distance beyond 3.

Example 2

    Input :  k = 2, nums = [4, 2, 1, 3, 6]
    Output: 5

    Explanation: The maximum possible minimum distance between any two cows will be 5 
    when 2 cows are placed at positions [1, 6]. 


Constraints

  2 <= n <= 10^5
  2 <= k <= n
  0 <= nums[i] <= 10^9


================================================================================================
                                This FAQs is other pattern 
                                like 
                                1. lower bound and upper bound
                                2. one D binary search 
                                3. BS on answers
                                4. Min(Max) or Max(Min)  <---
================================================================================================

Brute:

Approach: Linear Search 

class Solution {
private:
    bool canWePlace(vector<int> &nums, int dist, int cows) {
        
        int n = nums.size(); 
        
        int cntCows = 1; 
        
        int last = nums[0]; 
        
        for (int i = 1; i < n; i++) {
            if (nums[i] - last >= dist) {
                
                cntCows++; 
                
                last = nums[i]; 
            }
            if (cntCows >= cows) return true;
        }
        return false;
    }

public:
    int aggressiveCows(vector<int> &nums, int k) {
        
        int n = nums.size(); 
        sort(nums.begin(), nums.end());

        int limit = nums[n - 1] - nums[0];
        
        for (int dist = 1; dist <= limit; dist++) {

            if (canWePlace(nums, dist, k) == false) {
                return (dist - 1);
            }
        }
        return limit;
    }
};


------------------------------------------------------------------------------------------------

class Solution {
private:

    bool canWePlace(vector<int> &nums, int dist, int cows) {
        
        int n = nums.size(); 
        
        int cntCows = 1; 
        
        int last = nums[0];             // Greedy thinking 1st one placed at 1st position
        
        for (int i = 1; i < n; i++) {
            if (nums[i] - last >= dist) {
                
                cntCows++; 
                
                last = nums[i]; 
            }
            if (cntCows >= cows) return true;
        }
        return false;
    }

public:
    int aggressiveCows(vector<int> &nums, int k) {
        
        int n = nums.size(); 

        sort(nums.begin(), nums.end());         // sort
        
        int low = 1, high = nums[n - 1] - nums[0];

        while (low <= high) {
            int mid = (low + high) / 2;
            if (canWePlace(nums, mid, k) == true) {
                low = mid + 1;
            }
            else high = mid - 1;
        }
        return high;
    }
};



TC:  O(N log(Max - Min))

    - N = size of array
    - log(Max - Min) = binary search on answer

SC: O(1)