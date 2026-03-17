Search insert position

Given a sorted array of nums consisting of distinct integers and a target value, 
return the index if the target is found. 
If not, return the index where it would be if it were inserted in order.

deii nix: sounds like lower bound right ?


Example 1

    Input: nums = [1, 3, 5, 6], target = 5
    Output: 2

    Explanation: The target value 5 is found at index 2 in the sorted array. 
    Hence, the function returns 2.

Example 2

    Input: nums = [1, 3, 5, 6], target = 2
    Output: 1

    Explanation: The target value 2 is not found in the array. 
    However, it should be inserted at index 1 to maintain the sorted order of the array.

Example 3

    Input: nums = [1, 3, 5, 6], target = 7

    Output: 4

Constraints

  1 <= nums.length <= 10^5
  -10^5 <= nums[i] <= 10^5
  nums contains distinct values sorted in ascending order.
  -10^5<= target <= 10^5

----------------------------------------------------------------

Brute:

Approach: for loop

** similar to lower bound **

class Solution {
   public:
    int searchInsert(vector<int> &nums, int target) {
        for (int i = 0; i < nums.size(); ++i) {
            if (nums[i] >= target) {
                return i;
            }
        }

        return nums.size();
    }
};

----------------------------------------------------------------


Optimal:

Approach: binary search 

class Solution {
   public:
    int searchInsert(vector<int> &nums, int target) {
        int n = nums.size();
        int low = 0, high = n - 1;
        int ans = n;

        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] >= target) {
                ans = mid;
                high = mid - 1;
            }
            else {
                low = mid + 1;
            }
        }
        return ans;
    }
};




TC: O(logN)
SC: O(1)
