Leaders in an Array

Given an integer array nums, return a list of all the leaders in the array.
A leader in an array is an element whose value is strictly greater than all elements to its right in the given array. 
The rightmost element is always a leader. 
The elements in the leader array must appear in the order they appear in the nums array.


Example 1

    Input: nums = [1, 2, 5, 3, 1, 2]
    Output: [5, 3, 2]

    Explanation:
    2 is the rightmost element, 3 is the largest element in the index range [3, 5], 5 is the 
    largest element in the index range [2, 5]

Example 2

    Input: nums = [-3, 4, 5, 1, -4, -5]
    Output: [5, 1, -4, -5]

    Explanation:
    -5 is the rightmost element, -4 is the largest element in the index range [4, 5], 1 is the 
    largest element in the index range [3, 5] and 5 is the largest element in the range [2, 5]

Example 3

    Input: nums = [-3, 4, 5, 1, -30, -10]

    Output: [5, 1, -10]


Constraints

    1 <= nums.length <= 105
    -104 <= nums[i] <= 104


======================================================

Brute:

Approach: nested loops
NOTE : This approach leads to TLE for large inputs

class Solution {
   public:
    vector<int> leaders(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans;

        for (int i = 0; i < n; i++) {
            bool leader = true;

            for (int j = i + 1; j < n; j++) {
                if (nums[i] <= nums[j]) {
                    leader = false;
                    break;
                }
            }
            if (leader) {
                ans.push_back(nums[i]);
            }
        }

        return ans;
    }
};


Steps:
1. Initialize an empty vector ans to store the leaders
2. Traverse the input array using index i
3. For each element at index i, check all elements to its right using index j
4. If any element to the right is greater than or equal to nums[i], mark it as not a leader
5. If it remains a leader after checking all right elements, add it to ans
6. Return the ans vector containing all leaders


TC:
    - O(n^2) nested loops
SC:
    - O(1) no extra space

======================================================

Optimal:

Approach: single traversal from back


class Solution {
   public:
    vector<int> leaders(vector<int>& nums) {
        int n = nums.size();

        int maxi = nums[n - 1];

        vector<int> ans;
        ans.push_back(nums[n - 1]);     # last element is always leader.

        for (int i = nums.size() - 2; i >= 0; i--) {
            if (nums[i] > maxi) {
                ans.push_back(nums[i]);
                maxi = nums[i];
            }
        }
        reverse(ans.begin(), ans.end());
        return ans;
    }
};


Steps:

1. take the last element as the initial maximum (maxi) and add it to the result vector ans

    maxi = nums[n - 1];
    ------------------------
    | x |  |   |   |  |   |
    ------------------------
2. traverse the array from second last element to the first element

   if x in the array is greater than maxi, add it to ans and update maxi to new x

    maxi = x
    ------------------------
    | old_x | x |   |   |  |   
    ------------------------

3. after traversing the array, reverse the ans vector to maintain the original order of leaders
4. return the ans vector containing all leaders

TC:
    - O(n) for single traversal of the array
SC:
    - O(1) extra space (excluding the result vector)

