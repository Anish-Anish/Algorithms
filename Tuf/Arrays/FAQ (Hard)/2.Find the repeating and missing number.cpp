Find the repeating and missing number


Given an integer array nums of size n containing values from [1, n] and 
each value appears exactly once in the array, except for A, which appears twice and B which is missing.

Return the values A and B, as an array of size 2, where A appears in the 0-th index and B in the 1st index.

Note: You are not allowed to modify the original array.


Example 1

    Input: nums = [3, 5, 4, 1, 1]
    Output: [1, 2]

    Explanation: 1 appears two times in the array and 2 is missing from nums

Example 2

    Input: nums = [1, 2, 3, 6, 7, 5, 7]
    Output: [7, 4]

    Explanation: 7 appears two times in the array and 4 is missing from nums.


Example 3

    Input: nums = [6, 5, 7, 1, 8, 6, 4, 3, 2]
    Output: [6, 9]


Constraints

    n == nums.length
    1 <= n <= 105
    n - 2 elements in nums appear exactly once and are valued between [1, n].
    1 element in nums appears twice, and is valued between [1, n].


======================================================

Brute:

Approach: for loops + count


class Solution {
   public:
    vector<int> findMissingRepeatingNumbers(vector<int> nums) {
        int n = nums.size();

        int missing = -1, duplicate = -1;

        for (int i = 1; i <= n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == i) {
                    count++;
                }
            }
            if (count == 2)
                duplicate = i;
            else if (count == 0)
                missing = i;

            if (duplicate != -1 && missing != -1) break;
        }

        return {duplicate, missing};
    }
};

TC: O(N^2)

SC: O(1)


======================================================

Better:

Approach: Hashing

* * * when ever a count is required, think of hashing * * * 
* * * when ever a frequency is required, think of hashing * * *

