Find minimum in Rotated Sorted Array

Given an integer array nums of size N, sorted in ascending order with distinct values,
and then rotated an unknown number of times (between 1 and N), 
find the minimum element in the array.

Example 1

    Input : nums = [4, 5, 6, 7, 0, 1, 2, 3]
    Output: 0
    Explanation: Here, the element 0 is the minimum element in the array.

Example 2

    Input : nums = [3, 4, 5, 1, 2]
    Output: 1
    Explanation:Here, the element 1 is the minimum element in the array.

Example 3

    Input : nums = [4, 5, 6, 7, -7, 1, 2, 3]
    Output: -7


Constraints

    n == nums.length
    1 <= n <= 10^4
    -10^4 <= nums[i] <= 10^4
    All the integers of nums are unique.
    nums is sorted and rotated between 1 and n times.

----------------------------------------------------------------


Brute:

Approach: linear search 


-----------------------------------------------------------------

Optimal:

Approach: Binary Search 

key Takeaway:

- eliminate the left or right half
- the start of the sorted part will always have the minimum element 
- no need to compare the exact match of the element. 

class Solution {
   public:
    int findMin(vector<int>& arr) {
        int low = 0, high = arr.size() - 1;

        int ans = INT_MAX;
        while (low <= high) {
            int mid = (low + high) / 2;
            if (arr[low] <= arr[mid]) {
                ans = min(ans, arr[low]);

                low = mid + 1;
            } else {
                ans = min(ans, arr[mid]);

                high = mid - 1;
            }
        }
        return ans;
    }
};


TC: O(logN)
SC: O(1)

