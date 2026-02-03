Find missing number


Given an integer array of size n containing distinct values in the range from 0 to n (inclusive),
return the only number missing from the array within this range.


Example 1

    Input: nums = [0, 2, 3, 1, 4]
    Output: 5

    Explanation:
    nums contains 0, 1, 2, 3, 4 thus leaving 5 as the only missing number in the range [0, 5]


Example 2

    Input: nums = [0, 1, 2, 4, 5, 6]
    Output: 3

    Explanation:
    nums contains 0, 1, 2, 4, 5, 6 thus leaving 3 as the only missing number in the range [0, 6]


Example 3

    Input: nums = [1, 3, 6, 4, 2, 5]

    Output: 0


Constraints

    n == nums.length
    1 <= n <= 104
    0 <= nums[i] <= n
    All the numbers of nums are unique.

=====================================================

brute:

Approach: nested loops

class Solution {
   public:
    int missingNumber(vector<int>& nums) {
        int n = nums.size();

        for (int i = 0; i <= n; i++) {
            int flag = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == i) {
                    flag = 1;
                    break;
                }
            }

            if (flag == 0) return i;
        }

        return -1;
    }
};

steps:
1. traverse from 0 to n
2. for each i, traverse the array to check if i is present
3. if not present, return i

TC:
    - O(n^2) nested loops
SC:
    - O(1) no extra space

=====================================================

Better:

Approach: frequency array

class Solution {
   public:
    int missingNumber(vector<int>& nums) {
        int n = nums.size();

        int freq_arr[n + 1] = {0};

        for (auto num : nums) {
            freq_arr[num]++;
        }

        for (int i = 0; i <= n; i++) {
            if (freq_arr[i] == 0) {
                return i;
            }
        }

        return -1;
    }
};

steps:
1. create a frequency array of size n+1 initialized to 0
2. traverse the input array and mark the presence of each number in the frequency array
3. traverse the frequency array to find the index with 0 frequency and return it

TC:
    - O(n) for traversing the input array and frequency array
SC:
    - O(n) for frequency array


=====================================================

Optimal 1:

Approach: sum of first n natural numbers

class Solution {
   public:
    int missingNumber(vector<int>& nums) {
        int n = nums.size();

        int sum = (n * (n + 1)) / 2;

        int arr_sum = 0;
        for (int i = 0; i < n; i++) {
            arr_sum += nums[i];
        }

        return (sum - arr_sum);
    }
};


steps:
1. calculate the expected sum of first n natural numbers using the formula n(n+1)/
2. calculate the actual sum of the elements in the input array
3. subtract the actual sum from the expected sum to find the missing number

TC:
    - O(n) for traversing the input array
SC:
    - O(1) no extra space

=====================================================

Optimal 2:

Approach: using XOR

class Solution {
   public:
    int missingNumber(vector<int>& nums) {
        int n = nums.size();

        int xor1 = 0, xor2 = 0;

        for (int i = 0; i < n; i++) {
            xor1 = xor1 ^ (i + 1);
            xor2 = xor2 ^ nums[i];
        }

        return (xor1 ^ xor2);
    }
};

steps:
1. traverse the input array, for each index i, update xor1 with (i+1) and xor2 with the element at index i
2. after the loop, xor1 will have the XOR of all numbers from 1 to n, and xor2 will have the XOR of all elements in the array
3. the missing number will be the XOR of xor1 and xor2

TC:
    - O(n) for traversing the input array
SC:
    - O(1) no extra space
