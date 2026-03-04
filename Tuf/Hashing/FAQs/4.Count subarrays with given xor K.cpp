Count subarrays with given xor K

Given an array of integers nums and an integer k, return the total number of subarrays whose XOR equals to k.

Example 1

    Input : nums = [4, 2, 2, 6, 4], k = 6
    Output : 4
    Explanation : The subarrays having XOR of their elements as 6 are [4, 2],  [4, 2, 2, 6, 4], [2, 2, 6], and [6]

Example 2

    Input :nums = [5, 6, 7, 8, 9], k = 5
    Output : 2
    Explanation : The subarrays having XOR of their elements as 5 are [5] and [5, 6, 7, 8, 9]


Constraints

  1 <= nums.length <= 105
  1 <= nums[i] <= 109
  1 <= k <= 109


===========================================================================

Brute:

Approach:  3 for loops

int subarraysWithXorK(vector<int>& nums, int k) {
        int n = nums.size(); 
        int cnt = 0;

        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int xorr = 0;
                for (int K = i; K <= j; K++) {
                    xorr = xorr ^ nums[K];
                }
                if (xorr == k) cnt++;
            }
        }
        return cnt;
    }

TC: O(N^3)
SC: O(1)

==============================================================================

Better: 

Approach: 2 for loops

int subarraysWithXorK(vector<int>& nums, int k) {
        int n = nums.size(); 
        int cnt = 0;

        for (int i = 0; i < n; i++) {
            int xorr = 0;
            for (int j = i; j < n; j++) {
                
                xorr = xorr ^ nums[j];

                if (xorr == k) cnt++;
            }
        }
        return cnt;
    }

TC: O(N^2)
SC: O(1)


====================================================================================


Optimal: 


Approach:  Hashing + XOR (3. similar to count subarrays with sum k)


class Solution{
public:
    int subarraysWithXorK(vector<int> &nums, int k) {
        
        int n = nums.size(); 
        int xr = 0;
        map<int, int> mpp; 
        // setting the value of 0.
        mpp[xr]++; 
        int cnt = 0;

        for (int i = 0; i < n; i++) {
            // prefix XOR till index i:
            xr = xr ^ nums[i];

            // By formula: x = xr^k:
            int x = xr ^ k;

            // add the occurrence of xr^k to the count:
            cnt += mpp[x];

            // Insert the prefix xor till index i into the map:
            mpp[xr]++;
        }
        return cnt;
    }
};



TC: O(N)
SC: O(N)

