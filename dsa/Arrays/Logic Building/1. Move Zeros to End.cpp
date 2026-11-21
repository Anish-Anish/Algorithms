Move Zeros to End

Given an integer array nums, move all the 0's to the end of the array. 
The relative order of the other elements must remain the same.
This must be done in place, without making a copy of the array.


Example 1

    Input: nums = [0, 1, 4, 0, 5, 2]
    Output: [1, 4, 5, 2, 0, 0]

    Explanation: Both the zeroes are moved to the end and the order of the other elements stay the same

Example 2

    Input: nums = [0, 0, 0, 1, 3, -2]
    Output: [1, 3, -2, 0, 0, 0]

    Explanation: All 3 zeroes are moved to the end and the order of the other elements stay the same

Example 3

    Input: nums = [0, 20, 0, -20, 0, 20]
    Output: [20, -20, 20, 0, 0, 0]


Constraints

    1 <= nums.length <= 105
    -104 <=nums[i] <= 104



==============================================

brute:  

class Solution {
   public:
    void moveZeroes(vector<int>& nums) {
        vector<int> temp;

        for (int i = 0; i < nums.size(); i++) {
            if (nums[i] != 0) {
                temp.push_back(nums[i]);
            }
        }

        for (int i = 0; i < temp.size(); i++) {
            nums[i] = temp[i];
        }

        for (int i = temp.size(); i < nums.size(); i++) {
            nums[i] = 0;
        }
    }
};



steps:
    1. push all non-zero elements to temp 
    2. copy temp to nums
    3. fill remaining elements with in nums with  0


TC:
    - O(n) + O(n) + O(n-x) = O(2n)

      O(n) for pushing non-zero elements + O(n) for copying + O(n-x) remaining elements to 0

SC:
    - O(n) for temp array


==============================================

optimal:  2 pointers

class Solution {
   public:
    void moveZeroes(vector<int>& nums) {
        int n = nums.size();
        int j = 0;

        for (int i = 0; i < n; i++) {
            if (nums[i] != 0) {
                swap(nums[i], nums[j]);
                j++;
            }
        }
    }
};


steps:
    1. point the pointer in the 1st 0th place (IDK: how the 1st element is 0 always in all test cases)
    2. traverse the array with i
    3. whenever non-zero element is found, swap with j & increment j


TC:
    - O(n) single traversal
SC:
    - O(1) in-place



====================================================


bubble sort wont work

beacase in this question we need to maintain relative order of elements
but bubble sort will work to move 0's and it will not maintain relative order of other non zero elements


class Solution {
   public:
    void moveZeroes(vector<int>& nums) {
        int n = nums.size();

        for (int i = n - 1; i >= 0; i--) {
            for (int j = 0; j < i; j++) {
                if (nums[j] == 0) {
                    swap(nums[j], nums[i]);
                }
            }
        }
    }
};


input: [0, 0, 0, 1, 3, -2]

Your Output: -2 3 1 0 0 0

Expected Output: 1 3 -2 0 0 0