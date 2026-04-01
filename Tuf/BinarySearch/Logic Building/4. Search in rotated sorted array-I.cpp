Search in rotated sorted array-I

Given an integer array nums, sorted in ascending order (with distinct values) 
and a target value k. The array is rotated at some pivot point that is unknown. 
Find the index at which k is present and if k is not present return -1.


Example 1

    Input : nums = [4, 5, 6, 7, 0, 1, 2], k = 0
    Output: 4

    Explanation: Here, the target is 0. 
    We can see that 0 is present in the given rotated sorted array, nums. 
    Thus, we get output as 4, which is the index at which 0 is present in the array.

Example 2

    Input: nums = [4, 5, 6, 7, 0, 1, 2], k = 3
    Output: -1

    Explanation: Here, the target is 3. Since 3 is not present in the given rotated sorted array. 
    Thus, we get the output as -1.

Example 3

    Input: nums = [4, 5, 6, 7, 0, 1, 2], k = 5
    Output: 1

Constraints

  1 <= nums.length <= 10^4
  -10^4 <= nums[i] <= 10^4
  All values of nums are unique.
  nums is an ascending array that is possibly rotated.
  -10^4 <= k <= 10^4

----------------------------------------------------------------

Brute:

Approach: Linear Search

Tc: O(n)
SC: O(1)

-----------------------------------------------------------------

Optimal:

Approach: Binary Search 

key Takeaway: 
 - identify the sorted half technique 
 - and then eliminate it. 
 - it may be right half or left half 


class Solution {
public:
   
    int search(vector<int>& nums, int target) {
        int low = 0, high = nums.size() - 1; 

        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] == target) return mid;

            if (nums[low] <= nums[mid]) {
                if (nums[low] <= target && target <= nums[mid]) { // <= equal is important else we miss the element
                    high = mid - 1;
                } else {
                    low = mid + 1;
                }
            } else {

                if (nums[mid] <= target && target <= nums[high]) {  // <= equal is important else we miss the element
                        
                    low = mid + 1;
                } else {
                    
                    high = mid - 1;
                }
            }
        }
        
        return -1; 
    }
};


TC: O(logn)

SC: O(1)