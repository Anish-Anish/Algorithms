Maximum Product Subarray in an Array


Given an integer array nums. Find the subarray with the largest product, and
return the product of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.


Example 1

    Input: nums = [4, 5, 3, 7, 1, 2]
    Output: 840

    Explanation:

    The largest product is given by the whole array itself

Example 2

    Input: nums = [-5, 0, -2]
    Output: 0

    Explanation:

    The largest product is achieved with the following 
    subarrays [0], [-5, 0], [0, -2], [-5, 0, -2].

Constraints

1 <= nums.length <= 104
-10 <= nums[i] <= 10
-109 <= product of any prefix or suffix of nums <= 109

=====================================================================

Brute:


Approach: loops


class Solution {
   public:
    int maxProduct(vector<int>& nums) {
        int result = INT_MIN;

        for (int i = 0; i < nums.size(); i++) {
            for (int j = i; j < nums.size(); j++) {
                int prod = 1;

                for (int k = i; k <= j; k++) {
                    prod *= nums[k];
                }

                result = max(result, prod);
            }
        }

        return result;
    }
};


TC: O(N^3)
SC: O(1)

-------------------------------------------------------------------------------------


Better:

Approach: loops

class Solution {
   public:
    int maxProduct(vector<int>& nums) {
        int result = nums[0];

        for (int i = 0; i < nums.size(); i++) {
            int p = nums[i];

            for (int j = i + 1; j < nums.size(); j++) {
                result = max(result, p);

                p *= nums[j];
            }

            result = max(result, p);
        }

        return result;
    }
};


TC: O(N^2)
SC: O(1)


-------------------------------------------------------------------------------------

Optimal:

Approach: prefix & suffix product


class Solution {
   public:
    int maxProduct(vector<int>& nums) {
        int n = nums.size();

        int ans = INT_MIN;

        int prefix = 1, suffix = 1;

        for (int i = 0; i < n; i++) {
            if (prefix == 0) prefix = 1;
            if (suffix == 0) suffix = 1;

            prefix *= nums[i];
            suffix *= nums[n - i - 1];

            ans = max(ans, max(prefix, suffix));
        }

        return ans;
    }
};


TC: O(N)
SC: O(1)





