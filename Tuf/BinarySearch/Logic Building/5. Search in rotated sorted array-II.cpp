Search in rotated sorted array-II ( Duplicates)
 
Given an integer array nums, sorted in ascending order (may contain duplicate values) 
and a target value k. Now the array is rotated at some pivot point unknown to you. 
Return True if k is present and otherwise, return False.


Example 1

    Input : nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6], k = 3
    Output: True

    Explanation: The element 3 is present in the array. So, the answer is True.

Example 2

    Input : nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6], k = 10
    Output: False

    Explanation:The element 10 is not present in the array. So, the answer is False.


Constraints

  1 <= nums.length <= 10^4
  -10^4 <= nums[i] <= 10^4
  nums is guaranteed to be rotated at some pivot.
  -10^4 <= k <= 10^4

----------------------------------------------------------------

Brute:

Approach: Linear Search

TC: O(N)
SC: O(1)


----------------------------------------------------------------

Optimal:

Approach: Binary Search

Key Takeaway:
- trim down the condition arr[low] = arr[mid] == arr[high]
- similar to search in rotated sorted array I
- only diff is the condition arr[low] = arr[mid] == arr[high]


[3, 1, 2, 3, 3, 3, 3, 3]        target = 1
 |        |           |
low      mid         high


[3, 1, 2, 3, 3, 3, 3, 3]       --> we tried to trim down the search space 
    |     |        |   
   low   mid      high




class Solution {
public:
   
    int search(vector<int>& nums, int target) {
        int low = 0, high = nums.size() - 1; 

        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] == target) return true;



            if(arr[low] == arr[mid] && arr[mid]==arr[high]){
                low ++;
                high --;
                continue;
            }

            

            if (nums[low] <= nums[mid]) {
                if (nums[low] <= target && target <= nums[mid]) {
                    high = mid - 1;
                } else {
                    low = mid + 1;
                }
            } else {

                if (nums[mid] <= target && target <= nums[high]) {
                        
                    low = mid + 1;
                } else {
                    
                    high = mid - 1;
                }
            }
        }
        
        return -1; 
    }
};


TC: O(logN)
SC: O(1)