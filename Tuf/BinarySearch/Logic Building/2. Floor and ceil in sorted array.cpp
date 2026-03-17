Floor and Ceil in Sorted Array

Given a sorted array nums and an integer x. 
Find the floor and ceil of x in nums. 
The floor of x is the largest element in the array which is smaller than or equal to x. 
The ceiling of x is the smallest element in the array 
greater than or equal to x. If no floor or ceil exists, output -1.


Example 1

    Input : nums =[3, 4, 4, 7, 8, 10], x= 5
    Output: 4 7
    Explanation: The floor of 5 in the array is 4, and the ceiling of 5 in the array is 7.

Example 2

    Input : nums =[3, 4, 4, 7, 8, 10], x= 8
    Output: 8 8
    Explanation: The floor of 8 in the array is 8, and the ceiling of 8 in the array is also 8.

Constraints

  1 <= nums.length <= 10^5 
  0 < nums[i], x < 10^5 
  nums is sorted in ascending order.

----------------------------------------------------------------

Solution:

Approach: binary search (iterative)

Takeaway:
- slight modification in lower and upper bound 
- no mid == x search is required 
- only upper and lower bound search is required for this kind of problem
- ceil is lower bound 



arr = [10, 20, 30, 40, 50]
x = 25 (x not in array)

floor = 20
ceil = 30


class Solution {
   private:
    int findFloor(vector<int>& nums, int n, int x) {
        int low = 0, high = n - 1;
        int ans = -1;

        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] <= x) {
                ans = nums[mid];
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return ans;
    }

    int findCeil(vector<int>& nums, int n, int x) {
        int low = 0, high = n - 1;
        int ans = -1;

        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] >= x) {
                ans = nums[mid];
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }

        return ans;
    }

   public:

    vector<int> getFloorAndCeil(vector<int> nums, int x) {
        int n = nums.size();
        int floor = findFloor(nums, n, x);
        int ceil = findCeil(nums, n, x);
        return {floor, ceil};
    }
};


TC: O(logN)
SC: O(1)
