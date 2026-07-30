Given an integer array nums and a non-negative integer k, rotate the array to the left by k steps.


Example 1

    Input: nums = [1, 2, 3, 4, 5, 6], k = 2
    Output: nums = [3, 4, 5, 6, 1, 2]

    Explanation:

        rotate 1 step to the left: [2, 3, 4, 5, 6, 1]
        rotate 2 steps to the left: [3, 4, 5, 6, 1, 2]

Example 2

    Input: nums = [3, 4, 1, 5, 3, -5], k = 8
    Output: nums = [1, 5, 3, -5, 3, 4]

    Explanation:
        rotate 1 step to the left: [4, 1, 5, 3, -5, 3]
        rotate 2 steps to the left: [1, 5, 3, -5, 3, 4]
        rotate 3 steps to the left: [5, 3, -5, 3, 4, 1]
        rotate 4 steps to the left: [3, -5, 3, 4, 1, 5]
        rotate 5 steps to the left: [-5, 3, 4, 1, 5, 3]
        rotate 6 steps to the left: [3, 4, 1, 5, 3, -5]
        rotate 7 steps to the left: [4, 1, 5, 3, -5, 3]
        rotate 8 steps to the left: [1, 5, 3, -5, 3, 4]

Example 3

    Input: nums = [1, 2, 3, 4, 5], k = 4
    Output: [5, 1, 2, 3, 4]

Constraints

    1 <= nums.length <= 105
    -104 <= nums[i] <= 104
    0 <= k <= 105

=====================================================


brute:

class Solution {
   public:
    void rotateArray(vector<int>& nums, int k) {
        int n = nums.size();

        k = k % n;          // To avoid unnecessary rotations

        vector<int> temp;

        for (int i = 0; i < k; i++) {
            temp.push_back(nums[i]);
        }

        for (int i = k; i < n; i++) {
            nums[i - k] = nums[i];
        }

        for (int i = 0; i < k; i++) {
            nums[n - k + i] = temp[i];
        }
    }
};



steps:
1. k is greater than n, then k = k % n to handle extra rotations
2. store first k elements in temp
3. shift remaining elements to left by k places
    --------------------------
    | 1 | 2  | 3 | 4 | 5 | 6 |   
    --------------------------
             ↙️
    -------------------------
    | 3 | 4 | 5 | 6 |  |   |
    -------------------------
                   k      N

4. copy temp elements to end of array


TC:
    - O(K) + O(n-k) + O(k) = O(2n) ~ O(n)
    
    O(K) for temp array + O(n-k) for shifting + O(k) for copying back
SC:
    - O(k) for temp array




=====================================================


optimal: reverse array + 2 pointers to swap 


class Solution {

private:
    void swapper(int start, int end, vector<int>& nums){

        while(start<end){
            int temp = nums[start];
            nums[start] = nums[end];
            nums[end]= temp;
            start ++;
            end --;
        }
    }

public:
    void rotate(vector<int>& nums, int k) {
        
        int n = nums.size();

        k = k % n;

        swapper(0, n-k-1 ,nums);
        swapper(n-k, n-1,nums);
        swapper(0,n-1,nums);
    }
};



If:
n = 6
k = 9
then:
k = 9 % 6 = 3

So the calls become:

swapper(0, n-k-1, nums); // swapper(0, 2, nums)
swapper(n-k, n-1, nums); // swapper(3, 5, nums)
swapper(0, n-1, nums); // swapper(0, 5, nums)


steps:
1. k is greater than n, then k = k % n to handle extra rotations
2. reverse first k elements (ex: k=2)

    ---------------------------
    | 1 | 2  | 3 | 4 | 5 | 6 |   
    ---------------------------
     ↘️    k
    ---------------------------
    | 2 | 1  | 3 | 4 | 5 | 6 |   
    ---------------------------

3. reverse remaining n-k elements

    ---------------------------
    | 2 | 1  | 3 | 4 | 5 | 6 |   
    ---------------------------
               ↘️
    ---------------------------
    | 2 | 1  | 6 | 5 | 4 | 3 |   
    ---------------------------
    
4. reverse the whole array

    ---------------------------
    | 2 | 1  | 6 | 5 | 4 | 3 |   
    ---------------------------
          ↘️
    ---------------------------
    | 3 | 4  | 5 | 6 | 1 | 2 |   
    ---------------------------


TC:
    - O(n) single traversal of array
SC:
    - O(1) in-place