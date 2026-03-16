Find out how many times the array is rotated

Given an integer array nums of size n, sorted in ascending order with distinct values. 
The array has been right rotated an unknown number of times, between 0 and n-1 (including). 
Determine the number of rotations performed on the array.


Example 1

    Input : nums = [4, 5, 6, 7, 0, 1, 2, 3]
    Output: 4

    Explanation: The original array should be [0, 1, 2, 3, 4, 5, 6, 7]. 
    So, we can notice that the array has been rotated 4 times.

Example 2

    Input: nums = [3, 4, 5, 1, 2]
    Output: 3

    Explanation: The original array should be [1, 2, 3, 4, 5]. 
    So, we can notice that the array has been rotated 3 times.

Example 3

    Input: nums = [4, 5, 1, 2]
    Output: 2


Constraints

    n == nums.length
    1 <= n <= 10^4
    -10^4 <= nums[i] <= 10^4
    All the integers of nums are unique.

----------------------------------------------------------------


Brute:

Approach: Linear Search


int findKRotation(vector<int>& nums) {
        
        int n = nums.size();  
        
        int ans = INT_MAX, index = -1;  
        
        for (int i = 0; i < n; i++) {
            if (nums[i] < ans) {  
                ans = nums[i];  
                index = i;      
            }
        }
        return index;  
    }
example:

[4, 5, 6, 7, 0, 1, 2, 3]
 i    -->    i


----------------------------------------------------------------

Optimal:

Approach: Binary Search 

key Takeaway:





class Solution {
public:
    int findKRotation(vector<int>& nums) {
        int low = 0, high = nums.size() - 1;
        int ans = INT_MAX;
        int index = -1;
        while (low <= high) {
            int mid = (low + high) / 2;
            
            /* Search space is already sorted then nums[low] will always be 
            the minimum in that search space */

            if (nums[low] <= nums[high]) {
                if (nums[low] < ans) {
                    index = low;
                    ans = nums[low];
                }
                break;
            }
            // If left part is sorted update the ans
            if (nums[low] <= nums[mid]) {
                if (nums[low] < ans) {
                    index = low;
                    ans = nums[low];
                }
                // Eliminate left half
                low = mid + 1;
            }
            else { 
                /*update the ans if it is less than nums[mid] */
                if (nums[mid] < ans) {
                    index = mid;
                    ans = nums[mid];
                }
                // Eliminate right half
                high = mid - 1;
            }
        }
        return index;
    }
};

TC: O(logN)

SC: O(1)


----------------------------------------------------------------

