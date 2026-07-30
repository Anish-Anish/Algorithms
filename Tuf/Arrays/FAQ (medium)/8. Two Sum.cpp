Two Sum

Given an array of integers nums and an integer target. Return the indices(0 - indexed) of 
two elements in nums such that they add up to target.

Each input will have exactly one solution, and the same element cannot be used twice. 
Return the answer in increasing order.


Example 1

    Input: nums = [1, 6, 2, 10, 3], target = 7
    Output: [0, 1]

    Explanation: nums[0] + nums[1] = 1 + 6 = 7


Example 2

    Input: nums = [1, 3, 5, -7, 6, -3], target = 0
    Output: [1, 5]

    Explanation: nums[1] + nums[5] = 3 + (-3) = 0


Example 3

    Input: nums = [-6, 7, 1, -7, 6, 2], target = 3
    Output: [2, 5]

Constraints

    2 <= nums.length <= 105
    -104 <= nums[i] <= 104
    -105 <= target <= 105
    Only one valid answer exists.

=======================================================


Brute:

Approach: nested for loops

Variations : - they ask return the indices of the 2 numbers
             - they ask if the sum exists or not (yes/no)
             
             * both follow some diff approach *

class Solution {
   public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int n = nums.size();

        vector<int> ans;

        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (nums[i] + nums[j] == target) {
                    ans.push_back(i);
                    ans.push_back(j);
                    return ans;
                }
            }
        }

        return {-1, -1};
    }
};


TC: O(N^2)
    - 2 nested for loops

SC: O(1)
    - Constant space



==============================================

Better:

Approach: Hashmap

        [1, 6, 2, 10, 3]
         i

        rem = target - arr[i]
        rem = 7 - 1 = 6

        check 6 is present with its index in map
        if not, then add ele 1 with its index to map

        |            |
        |            |
        |            |
        |   (6 , 1)  |
        |            |
        |   (1 , 0)  |
        --------------

class Solution {
   public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int n = nums.size();
        unordered_map<int, int> mpp;

        vector<int> ans;

        for (int i = 0; i < n; i++) {
            int num = nums[i];

            int rem = target - num;

            if (mpp.find(rem) != mpp.end()) {
                return {mpp[rem], i};

            } else {
                mpp[num] = i;
            }
        }

        return {-1, -1};
    }
};

Observations:
- iterate the entire array once 
- find the remaning element for the current element
- check remaning element is present in the hashmap
    - if yes, return the indices
    - else, add current element to hashmap


TC: O(N)
    - 1 for loop

SC: O(N)
    - Extra space for hashmap



==============================================

Optimal:

Approach: Sorting + 2 pointers -> bcz they asked to return indices

Variations : 
    - they ask return the indices of the 2 numbers
    - they ask if the sum exists or not (yes/no)


    for variation 1 : 
        this is not efficient approach because we need to return the indices of the 2 numbers
        so we need to store the original indices of the elements in the array
    
    for variation 2 : 
        this is efficient approach
        bcz we are returning True or False
    

class Solution {
   public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int n = nums.size();

        vector<int> ans;

        vector<vector<int>> ele;

        for (int i = 0; i < n; i++) {
            ele.push_back({nums[i], i});
        }

        sort(ele.begin(), ele.end(), [](const vector<int>& a, const vector<int>& b) {
                 return a[0] < b[0];
             });

        int left = 0, right = n - 1;

        while (left < right) {
            int sum = ele[left][0] + ele[right][0];

            if (sum == target) {
                ans.push_back(ele[left][1]);
                ans.push_back(ele[right][1]);
                return ans;
            } else if (sum > target) {
                right--;
            } else {
                left++;
            }
        }

        return {-1, -1};
    }
};



// Optimal approach

vector<int> twoSum(vector<int>& nums, int target) {

    unordered_map<int,int> mp;

    for(int i=0;i<nums.size();i++){

        int need = target - nums[i];

        if(mp.count(need))
            return {mp[need],i};

        mp[nums[i]] = i;
    }

    return {};
}


Observations:
- here we are seding only the index not the elements not like 3 sum 
- approach may diff, not much hard so chill and easy and understanding

TC: O(NlogN) + O(N)
    - sorting + 1 for loop

SC: O(N)
    - Extra space for vector ele
    
