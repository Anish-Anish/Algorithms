Second Largest Element

Given an array of integers nums, return the second-largest element in the array. 
If the second-largest element does not exist, return -1.


Example 1

    Input: nums = [8, 8, 7, 6, 5]
    Output: 7

    Explanation: The largest value in nums is 8, the second largest is 7

Example 2

    Input: nums = [10, 10, 10, 10, 10]
    Output: -1

    Explanation: The only value in nums is 10, so there is no second largest value, thus -1 is returned

Example 3

    Input: nums = [7, 7, 2, 2, 10, 10, 10]
    Output:7


Constraints

    1 <= nums.length <= 105
    -104 <= nums[i] <= 104
    nums may contain duplicate elements.




=====================================================

brute:

Approach: sorting & traverse from end to start

 class Solution {
   public:
    int secondLargestElement(vector<int>& nums) {
        int n = nums.size() - 1;

        sort(nums.begin(), nums.end());
        
        int largest = nums.back();

        for (int i = n - 1; i >= 0; i--) {
            if (nums[i] != largest) {
                return nums[i];
            }
        }

        return -1;
    }
};


steps:
1. sort the array
2. traverse from end to start 
3. find the second largest

TC: 
  - O(n log n) due to sorting


=====================================================

Better:

Approach: separate traversal to find largest & second largest

class Solution {
   public:
    int secondLargestElement(vector<int>& nums) {
        int n = nums.size();

        if (n < 2) return -1;

        int largest = INT_MIN, second_largest = INT_MIN;

        for (int i = 0; i < n; i++) {
            largest = max(nums[i], largest);
        }

        for (int i = 0; i < n; i++) {
            if (nums[i] != largest) {
                second_largest = max(nums[i], second_largest);
            }
        }

        return second_largest == INT_MIN ? -1 : second_largest;
    }
};



Steps:
1. find the largest element
2. traverse again to find the second largest element which is not equal to largest


TC:
    - O(n) + O(n) = O(2n) ~ O(n)
SC:
    - O(1)

=====================================================


optimal: 

Approach: single traversal reassigning largest & second largest

class Solution {
   public:
    int secondLargestElement(vector<int>& nums) {
        // your code goes here

        int largest = INT_MIN, second_largest = INT_MIN;

        for (int i = 0; i < nums.size(); i++) {
            if (nums[i] > largest) {
                second_largest = largest;
                largest = nums[i];

            } else if (nums[i] > second_largest && nums[i] != largest) {
                second_largest = nums[i];
            }
        }

        return second_largest == INT_MIN ? -1 : second_largest;
    }
};



Steps:
1. single traversal to find largest & second largest
2. compare current element with largest
3. if curr element is not greater then largest element but it is greater then second_largest in 
this case we need to check the condition (nums[i] != largest) to avoid assigning the same value to second_largest.

TC:
    - O(n)
SC:
    - O(1)
    