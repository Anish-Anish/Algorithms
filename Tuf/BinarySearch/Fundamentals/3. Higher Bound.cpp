Upper Bound

Given a sorted array of nums and an integer x, 
write a program to find the upper bound of x.
The upper bound of x is defined as the smallest index i such that nums[i] > x.

If no such index is found, return the size of the array.


Example 1
    Input : n= 4, nums = [1,2,2,3], x = 2
    Output:3

    Explanation: Index 3 is the smallest index such that arr[3] > x.

Example 2
    Input : n = 5, nums = [3,5,8,15,19], x = 9
    Output: 3

    Explanation: Index 3 is the smallest index such that arr[3] > x.

Example 3

    Input : n = 5, nums = [3,5,8,15,19], x = 3
    Output: 1

    Explanation: Index 1 is the smallest index such that arr[1] > x.

Constraints

  1 <= nums.length <= 105
  -105 < nums[i], x < 105
  nums is sorted in ascending order.

----------------------------------------------------------------

Brute:


class Solution
{
public:

    int upperBound(vector<int> &nums, int x)
    {
        int n = nums.size();

        for (int i = 0; i < n; i++)
        {
            if (nums[i] > x)
            {
                return i;
            }
        }
        return n;
    }
};

TC: O(N)
SC: O(1)


----------------------------------------------------------------
Optimal:

Approach: binary search (iterative)


key Takeaway:
-  only difference between lower bound and upper bound is 
    - lower bound: nums[mid] >= x
    - upper bound: nums[mid] > x


class Solution {
   private:
    int helper(vector<int> &nums, int low, int high, int x) {
        int ans = nums.size();

        while (low <= high) {
            int mid = (high + low) / 2;

            if (nums[mid] > x) {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return ans;
    }

   public:
    int upperBound(vector<int> &nums, int x) {
        return helper(nums, 0, nums.size(), x);
    }
};

