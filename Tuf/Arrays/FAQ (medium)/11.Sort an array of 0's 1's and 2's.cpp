Sort an array of 0's 1's and 2's


Given an array nums consisting of only 0, 1, or 2. Sort the array in non-decreasing order.
The sorting must be done in-place, without making a copy of the original array.


Example 1

    Input: nums = [1, 0, 2, 1, 0]
    Output: [0, 0, 1, 1, 2]

    Explanation: The nums array in sorted order has 2 zeroes, 2 ones and 1 two

Example 2

    Input: nums = [0, 0, 1, 1, 1]
    Output: [0, 0, 1, 1, 1]

    Explanation: The nums array in sorted order has 2 zeroes, 3 ones and zero twos

Example 3

    Input: nums = [1, 1, 2, 2, 1]
    Output: [1, 1, 1, 2, 2]

    Explanation: The nums array in sorted order has 2 zeroes, 3 ones and zero twos

Constraints

    1 <= nums.length <= 10^5
    nums consists of 0, 1 and 2 only.


=======================================================

Brute:

Approach: nested for loops


class Solution {
public:

    void sortZeroOneTwo(vector<int>& nums) {

        sort(nums.begin(), nums.end());
    }
};


TC: O(NlogN)
    - sorting

SC: O(1)
    - Constant space

=======================================================

Better:

Approach: nested for loops

class Solution {
   public:
    void sortZeroOneTwo(vector<int>& nums) {
        int n = nums.size();

        int z = 0, o = 0, t = 0;

        for (int i = 0; i < n; i++) {
            if (nums[i] == 0)
                z++;
            else if (nums[i] == 1)
                o++;
            else
                t++;
        }

        for (int i = 0; i < z; i++) {
            nums[i] = 0;
        }
        for (int i = z; i < z + o; i++) {
            nums[i] = 1;
        }
        for (int i = z + o; i < n; i++) {
            nums[i] = 2;
        }
    }
};


TC: O(N) + O(N)  = O(2N) ~ O(N)
    - 2 for loops

SC: O(1)
    - Constant space

=======================================================

Optimal:

Approach:  * * * Dutch national flag algorithm * * *


[0 ... low-1]        -> 0      (extreme left)

[low ... mid-1]      -> 1

[high+1 ... n-1]     -> 2     (extreme right)



        0        low-1   low      mid-1   mid        high   high+1     n-1
        |          |       |        |      |          |       |         |
        v          v       v        v      v          v       v         v

arr = [ 0  0  0  0 0       1 1  1 1 1       ? ? ? ? ? ?       2 2  2  2 2  ]
                           ^ ^ ^ ^ ^ ^
                                        (unprocessed: 0/1/2)

      |                                |                     |              |
      ----------------------------------                     ----------------

                  sorted                    unsorted               sorted
imagine 


class Solution {
   public:
    void sortZeroOneTwo(vector<int>& nums) {
        int n = nums.size();
        int low = 0, mid = 0, high = n - 1;

        while (mid <= high) {
            if (nums[mid] == 0) {
                swap(nums[low], nums[mid]);
                low++;
                mid++;
            } else if (nums[mid] == 1) {
                mid++;
            } else {
                swap(nums[mid], nums[high]);
                high--;
            }
        }
    }
};


Tc: O(N)
    - single while loop

Sc: O(1)
    - Constant space