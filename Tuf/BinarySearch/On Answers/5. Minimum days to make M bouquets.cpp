Minimum days to make M bouquets

Given n roses and an array nums where nums[i] denotes that the 'ith' 
rose will bloom on the nums[i]th day, only adjacent bloomed roses can be picked to make a bouquet.
Exactly k adjacent bloomed roses are required to make a single bouquet.
Find the minimum number of days required to make at least m bouquets, 
each containing k roses. Return -1 if it is not possible.


Example 1

    m = no of bouquets,
    k = no of consecutive flowers in a bouquet
    Input: n = 8, nums = [7, 7, 7, 7, 13, 11, 12, 7], m = 2, k = 3
                          |      |        |        |
                          ----k---        -----k----
    Output: 12

    Explanation: On the 12th the first 4 flowers and the last 3 flowers 
    would have already bloomed. So, we can easily make 2 bouquets, one with the first 3 
    and another with the last 3 flowers.

Example 2

Input: n = 5, nums = [1, 10, 3, 10, 2], m = 3, k = 2

Output: -1

Explanation: If we want to make 3 bouquets of 2 flowers each, we need at least 6 flowers.
But we are given only 5 flowers, so, we cannot make the bouquets.



Constraints

 1 <= n <= 10^5
 1 <= nums[i] <= 10^9
 1 <= m <= 10^6
 1 <= k <= n



---------------------------------------------------------------------

Brute: 

Approach: Linear search 


Search Space
low = min(nums) = 7
high = max(nums) = 13

🔄 Iteration 1
low = 7, high = 13
mid = 10
🌸 Check for day = 10
nums:   [7, 7, 7, 7, 13, 11, 12, 7]
bloom:   Y  Y  Y  Y   N   N   N   Y

👉 Count consecutive flowers:

[Y Y Y Y] → 4 flowers → 1 bouquet (k=3)
[N N N]
[Y] → not enough

👉 Total bouquets = 1 ❌ (< 2)

👉 Move RIGHT (need more days)

low = mid + 1 = 11

🔄 Iteration 2
low = 11, high = 13
mid = 12
🌸 Check for day = 12
nums:   [7, 7, 7, 7, 13, 11, 12, 7]
bloom:   Y  Y  Y  Y   N   Y   Y   Y

👉 Count consecutive:

[Y Y Y Y] → 4 → 1 bouquet
[N]
[Y Y Y] → 3 → 1 bouquet

👉 Total bouquets = 2 ✅

👉 Try smaller day (optimize)

high = mid - 1 = 11

🔄 Iteration 3
low = 11, high = 11
mid = 11
🌸 Check for day = 11
nums:   [7, 7, 7, 7, 13, 11, 12, 7]
bloom:   Y  Y  Y  Y   N   Y   N   Y

👉 Count:

[Y Y Y Y] → 4 → 1 bouquet
[N]
[Y] → not enough
[N]
[Y] → not enough

👉 Total bouquets = 1 ❌

👉 Move RIGHT

low = 12
❌ Loop Ends
low = 12, high = 11 → STOP
🎯 Final Answer
Minimum day = 12 ✅



class Solution {
private:

    bool possible(vector<int> &nums, int day, int m, int k) {
        int n = nums.size(); 
        
        int cnt = 0; 
        
        int noOfB = 0; 

        for (int i = 0; i < n; i++) {
            if (nums[i] <= day) {
                cnt++; 
            } else {
                noOfB += (cnt / k);
                
                cnt = 0; 
            }
        }
        noOfB += (cnt / k); // ALWAYS check: “What about the last segment?”

        return noOfB >= m; 
    }
public:
    int roseGarden(int n, vector<int> nums, int k, int m) {  
        // k - no of consecutive flowers in a bouquet, m - no of bouquets
        
        long long val = m * 1ll * k * 1ll; 
        
        if (val > n) return -1; 
        
        int mini = INT_MAX, maxi = INT_MIN;
        for (int i = 0; i < n; i++) {
            mini = min(mini, nums[i]); 
            maxi = max(maxi, nums[i]); 
        }

        for (int i = mini; i <= maxi; i++) {
            if (possible(nums, i, m, k))
                return i;
        }
        
        return -1; 
    }
};


TC: O((max-min+1) * N)
    - (max-min+1) = range of search space
    - N = size of array for checking the condition

SC: O(1)


------------------------------------------------------------------------------------



class Solution {
private:

    bool possible(vector<int> &nums, int day, int m, int k) {
        int n = nums.size(); 
        
        int cnt = 0; 
        
        int noOfB = 0; 

        for (int i = 0; i < n; i++) {
            if (nums[i] <= day) {
                cnt++; 
            } else {
                noOfB += (cnt / k);
                
                cnt = 0; 
            }
        }
        noOfB += (cnt / k); 

        return noOfB >= m; 
    }
public:
    int roseGarden(int n, vector<int> nums, int k, int m) {
        
        long long val = m * 1ll * k * 1ll; 
        
        if (val > n) return -1; 
        
        int mini = INT_MAX, maxi = INT_MIN;
        for (int i = 0; i < n; i++) {
            mini = min(mini, nums[i]); 
            maxi = max(maxi, nums[i]); 
        }

        int left = mini, right = maxi, ans = -1;

        while (left <= right) {
            
            int mid = left + (right - left) / 2; 
            
            if (possible(nums, mid, m, k)) {
                
                ans = mid; 
                
                right = mid - 1; 
            } else {
                left = mid + 1; 
            }
        }
        
        return ans; 
    }
};



TC: O(log(max-min+1) * N)
  - log(max-min+1) = range of search space
  - N = size of array for checking the condition

SC: O(1)
