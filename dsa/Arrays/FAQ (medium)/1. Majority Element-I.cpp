Majority Element-I


Given an integer array nums of size n, return the majority element of the array.
The majority element of an array is an element that appears more than n/2 times in the array. 
The array is guaranteed to have a majority element.


Example 1

    Input: nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
    Output: 7

    Explanation: The number 7 appears 5 times in the 9 sized array

Example 2

    Input: nums = [1, 1, 1, 2, 1, 2]
    Output: 1

    Explanation: The number 1 appears 4 times in the 6 sized array

Example 3

    Input: nums = [-1, -1, -1, -1]
    Output: -1


Constraints

    n == nums.length.
    1 <= n <= 105
    -104 <= nums[i] <= 104
    One value appears more than n/2 times.

======================================================


Brute:

Approach: frequency using nested loops

class Solution {
   public:
    int majorityElement(vector<int>& nums) {
        int n = nums.size();

        for (int i = 0; i < n; i++) {
            int cnt = 0;

            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) {
                    cnt++;
                }
            }

            if (cnt > (n / 2)) {
                return nums[i];
            }
        }

        return -1;
    }
};


Steps:
1. Get the size of the input array nums
2. For each element in the array, initialize a count variable cnt to 0
3. Traverse the array again to count the occurrences of the current element
4. If the count exceeds n/2, return the current element as the majority element

TC:
    - O(n^2) nested loops
SC:
    - O(1) no extra space


======================================================

Better:

Approach: Hash map frequency count


class Solution {
   public:
    int majorityElement(vector<int>& nums) {
        map<int, int> mpp;

        int n = nums.size();

        for (int i = 0; i < n; i++) {
            mpp[nums[i]]++;
        }

        for (auto it : mpp) {
            if (it.second > (n / 2)) {
                return it.first;
            }
        }

        return -1;
    }
};

Steps:
1. Create a map to store the frequency of each element
2. Traverse the input array and update the frequency count in the map
3. Traverse the map to find the element with frequency greater than n/2
4. Return that element as the majority element


TC:
    - O(n) for traversing the input array and map
SC:
    - O(n) for the map


======================================================

Optimal:

Approach: * * Boyer–Moore Majority Voting Algorithm * * 


class Solution {
   public:
    int majorityElement(vector<int>& nums) {
        int n = nums.size();

        int count = 0, ele;

        for (int i = 0; i < n; i++) {
            if (count == 0) {
                ele = nums[i];
                count = 1;
            } else if (ele == nums[i]) {
                count++;
            } else {
                count--;
            }
        }

        int count1 = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] == ele) {
                count1++;
            }
        }

        if (count1 > (n / 2)) {
            return ele;
        }
        return -1;
    }
};


Steps:
1. Initialize count to 0 and ele to store the potential majority element
2. Traverse the input array
3. If count is 0, set ele to the current element and count to 1
4. If the current element is equal to ele, increment count
5. If the current element is not equal to ele, decrement count
6. After the first pass, verify if ele is indeed the majority element by counting its occurrences


TC:
    - O(n) for traversing the input array twice
SC:
    - O(1) no extra space

