Search X in sorted array


Given a sorted array of integers nums with 0-based indexing, 
find the index of a specified target integer. If the target is found in the array, 
return its index. If the target is not found, return -1.


Example 1

    Input: nums = [-1,0,3,5,9,12], target = 9
    Output: 4

    Explanation: The target integer 9 exists in nums and its index is 4

Example 2

    Input: nums = [-1,0,3,5,9,12], target = 2
    Output: -1

    Explanation: The target integer 2 does not exist in nums so return -1

Example 3

    Input: nums = [-1,0,3,5,9,12], target = -1
    Output: 0

Constraints

    1 <= nums.length <= 10^5
    -10^5 < nums[i], target < 10^5
    nums is sorted in ascending order.

----------------------------------------------------------------

Iterative Approach:

class Solution{
public:
    int search(vector<int>& nums, int target) {
        int low = 0, high = nums.size() - 1;

        while (low <= high) {
            int mid = low + (high - low) / 2; 

            if (nums[mid] == target)
                return mid; 
            else if (target > nums[mid])
                low = mid + 1; 
            else
                high = mid - 1; 
        }

        return -1; 
    }
};

TC: O(logN)
SC: O(1)

----------------------------------------------------------------

recursive Approach: 

class Solution{

private:
    int helper(vector<int> &nums, int low, int high, int target){

        if(low>high) return -1;
        int mid = low +(high - low)/2;

        int ind=-1;

        if(target == nums[mid]) {
            ind = mid;
        }
        else if(target > nums[mid]){
            ind = helper(nums, mid+1, high, target);
        }
        else{
            ind = helper(nums,low, mid-1, target);
        }

        return ind;
 
    }
public:
    int search(vector<int> &nums, int target){
        
        return helper(nums, 0, nums.size()-1, target);
    }
};