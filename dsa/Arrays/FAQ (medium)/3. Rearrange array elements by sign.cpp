Rearrange array elements by sign

Given an integer array nums of even length consisting of an equal number of positive and negative integers.
Return the answer array in such a way that the given conditions are met:
Every consecutive pair of integers have opposite signs.


For all integers with the same sign, the order in which they were present in nums is preserved.
The rearranged array begins with a positive integer.


Example 1

    Input : nums = [2, 4, 5, -1, -3, -4]
    Output : [2, -1, 4, -3, 5, -4]

    Explanation: The positive number 2, 4, 5 maintain their relative positions and -1, -3, -4 maintain their relative positions

Example 2

    Input : nums = [1, -1, -3, -4, 2, 3]
    Output : [1, -1, 2, -3, 3, -4]

    Explanation: The positive number 1, 2, 3 maintain their relative positions and -1, -3, -4 maintain their relative positions

Example 3

    Input: nums = [-4, 4, -4, 4, -4, 4]
    Output: [4, -4, 4, -4, 4, -4]

Constraints

    2 <= nums.length <= 105
    1 <= | nums[i] | <= 104
    nums.length is an even number.
    Number of positive and negative numbers are equal.


======================================================

Brute: 
Approach -> using extra space

class Solution {
   public:
    vector<int> rearrangeArray(vector<int>& nums) {
        int n = nums.size();

        vector<int> pos;
        vector<int> neg;

        for (int i = 0; i < n; i++) {
            if (nums[i] > 0) {
                pos.push_back(nums[i]);
            } else {
                neg.push_back(nums[i]);
            }
        }

        for (int i = 0; i < n / 2; i++) {
            nums[2 * i] = pos[i];
            nums[2 * i + 1] = neg[i];
        }
        return nums;
    }
};

Steps:
1. Initialize 2 vectors pos and neg to store +ve and -ve numbers
2. Traverse the input array and separate +ve and -ve numbers into pos and neg vectors
3. Reconstruct the original array by placing elements from pos and neg alternately
4. Return the rearranged array


TC:
    - O(n) for traversing the input array
SC:
    - O(n) for storing +ve and -ve numbers

======================================================

Optimal:
Approach: in-place rearrangement using extra space for result


class Solution {
   public:
    vector<int> rearrangeArray(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n, 0);

        int pos_index = 0, neg_index = 1;

        for (int i = 0; i < n; i++) {
            if (nums[i] < 0) {
                ans[neg_index] = nums[i];
                neg_index += 2;
            } else {
                ans[pos_index] = nums[i];
                pos_index += 2;
            }
        }

        return ans;
    }
};


Steps:
1. Initialize a result vector ans of the same size as nums
2. Use two pointers pos_index and neg_index to track the positions for +ve and -ve numbers in ans
3. Traverse the input array and place +ve numbers at pos_index and -ve numbers at neg_index in ans
4. Increment pos_index and neg_index by 2 after placing each number

TC:
    - O(n) for traversing the input array
SC:
    - O(n) for the result array

not big improvement form the brute force approach 
