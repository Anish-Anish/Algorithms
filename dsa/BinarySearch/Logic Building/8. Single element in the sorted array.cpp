Single element in sorted array


Given an array nums sorted in non-decreasing order. 
Every number in the array except one appears twice. Find the single number in the array.

Example 1

    Input :nums = [1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6]
    Output:4

    Explanation: Only the number 4 appears once in the array.

Example 2

    Input : nums = [1, 1, 3, 5, 5]
    Output:3

    Explanation: Only the number 3 appears once in the array.

Constraints

  n == nums.length
  1 <= n <= 10^4
  -10^4 <= nums[i] <= 10^4

----------------------------------------------------------------

Brute I:

Approach: Linear Search


class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) {
        int n = nums.size(); 
        
        if (n == 1) return nums[0];

        for (int i = 0; i < n; i++) {
            if (i == 0) {
                if (nums[i] != nums[i + 1])
                    return nums[i];
            }
            else if (i == n - 1) {
                if (nums[i] != nums[i - 1])
                    return nums[i];
            }
            else {
                if (nums[i] != nums[i - 1] && nums[i] != nums[i + 1])
                    return nums[i];
            }
        }

        return -1;
    }
};

TC: O(N)
SC: O(1)

----------------------------------------------------------------


Brute: II 

Approach: XOR 

class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) {
        int n = nums.size(); 
        int ans = 0;
        
        for (int i = 0; i < n; i++) {
            ans = ans ^ nums[i];
        }
        
        return ans;
    }
};

TC: O(N)
SC: O(1)

----------------------------------------------------------------

Optimal: 

Approach: Binary Search 

 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
|    key Takeaway:                                                         |
|    - first & last element is checked, if that is not then middle elements|
|    - (even, odd) index of the element then the element is in right half  |
|    - (odd, even) index of the element then the element is in left half   |
 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
       
index  0  1  2  3  4  5  6  7  8  9  10 
arr = [1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6]
                      ----------------
       |           |                 |
      low          mid              high

mid is in odd index, then element is in right half. 


class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) {
        int n = nums.size(); 

        if (n == 1) return nums[0];
        if (nums[0] != nums[1]) return nums[0];
        if (nums[n - 1] != nums[n - 2]) return nums[n - 1];

        int low = 1, high = n - 2;
        while (low <= high) {
            int mid = (low + high) / 2;

            if (nums[mid] != nums[mid + 1] && nums[mid] != nums[mid - 1]) {
                return nums[mid];
            }
            if (                      
                (mid % 2 == 1 && nums[mid] == nums[mid - 1])      
                || 
                (mid % 2 == 0 && nums[mid] == nums[mid + 1])) {   ---> (even, odd) if mid is in odd mid-1 checking previous index, if mid is in even checking next index. 

                low = mid + 1;
            }
            else {

                high = mid - 1;
            }
        }


        return -1;
    }
};