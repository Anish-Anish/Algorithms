Longest subarray with sum K


Given an array nums of size n and an integer k, find the length of the 
longest sub-array that sums to k. If no such sub-array exists, return 0.


Example 1

    Input: nums = [10, 5, 2, 7, 1, 9],  k=15
    Output: 4

    Explanation:
    The longest sub-array with a sum equal to 15 is [5, 2, 7, 1], which has a length of 4. 
    This sub-array starts at index 1 and ends at index 4, and the sum of its elements (5 + 2 + 7 + 1) equals 15. 
    Therefore, the length of this sub-array is 4.

Example 2

    Input: nums = [-3, 2, 1], k=6
    Output: 0

    Explanation:
    There is no sub-array in the array that sums to 6. Therefore, the output is 0.

Example 3

    Input: nums = [-1, 1, 1], k=1
    Output: 3

Constraints

    1<=n<=105
    -105<=nums[i]<=105
    -109<= k<=109



======================================================================

Brute:

Approach: 3 nested loops

int longestSubarray(vector<int> &nums, int k)
    {
        int n = nums.size(); 
        int maxLength = 0;

        for (int i = 0; i < n; i++) { 

            for (int j = i; j < n; j++) { 
                
                int currentSum = 0;
                for (int idx = i; idx <= j; idx++) {
                    currentSum += nums[i];
                }

                if (currentSum == k)
                    maxLength = max(maxLength, endIndex - startIndex + 1);
            }
        }
        return maxLength;
    }


TC: O(n^3)
SC: O(1)


======================================================================

Better:

Approach: hashing + prefix sum


Example:

[  . . .  . . . . .]
|__________________|
          x 
          
  |_____||_________|
  [ x-k ]    [k]



class Solution{
public:
    int longestSubarray(vector<int> &nums, int k){
        int n = nums.size();

        map<long long, int> mp;

        int sum =0;
        int max_len = 0;
        for(int i=0;i<n;i++){
            
            sum+= nums[i];

            if(sum == k){
                max_len = max(max_len , i+1);
            }

            int rem = sum - k;

            if(mp.find(rem)!=mp.end()){
                int len = i - mp[rem];
                max_len = max(len, max_len);
            }

            if(mp.find(sum)== mp.end()){
                mp[sum] = i;
            }
        }
        return max_len;
    }
};


TC: O(n)
    - hashing operations take O(1) average case
    - single pass through array
SC: O(n)


=================================================================

Optimal: [this approach is only valid for +ve numbers]

Approach: 2 pointer and greedy 


class Solution {
   public:
    int longestSubarray(vector<int> &nums, int k) {
        int n = nums.size();

        int right = 0, left = 0;

        int max_len = 0;
        int sum =nums[0];

        while (right < n) {
            while (left <= right && sum > k) {
                sum -= nums[left];
                left++;
            }

            if (sum == k) {
                max_len = max(max_len, right - left + 1);
            }

            right++;

            if (right < n) {
                sum += nums[right];
            }
        }

        return max_len;
    }
};

TC: O(n)
    - why n but we are using 2 loops ?
    ans : even though we are using 2 loops, the inner loop runs at most n times in total across all iterations of the outer loop.
    This is because the right pointer moves forward at most n times, and the left pointer also moves forward at most n times.
    So the total number of operations is at most 2n, which is O(n).
SC: O(1)