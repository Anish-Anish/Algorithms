Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

 

Example 1:

Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
Explanation: After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].
Example 2:

Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121]
 

Constraints:

1 <= nums.length <= 104
-104 <= nums[i] <= 104
nums is sorted in non-decreasing order.
 


====================================================

---> Merge Sort Approach

class Solution {

private:
    void merge(vector<int>& nums, int low, int mid, int mindplusone, int high) {

        int i = low;
        int j = mindplusone;

        vector<int> ans;

        while(i<= mid && j <= high){
            if(nums[i]<nums[j]){
                ans.push_back(nums[i]);
                i++;
            }
            else{
                ans.push_back(nums[j]);
                j++;
            }
        }

         while (i <= mid) {
                ans.push_back(nums[i++]);
        }

            while (j <= high) {
                ans.push_back(nums[j++]);
            }

        for (int k = 0; k < ans.size(); k++) {
            nums[low + k] = ans[k];
        }
    }

    void ms(vector<int>& nums, int low, int high) {
        int mid = (low + high) / 2;

        if (low >= high) {
            nums[low] *= nums [low];
            return;
        }
        ms(nums, low, mid);

        ms(nums, mid + 1, high);


        merge(nums, low, mid, mid+1, high);
    }

public:
    vector<int> sortedSquares(vector<int>& nums) {

        int n = nums.size();
         

        ms(nums, 0, n - 1);
        return nums;
    }
};




====================================================

---> Two Pointer Approach

class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) {
        
        int n = nums.size();

        int low=0;
        int high =n-1;

        vector<int> ans(n,0);
        for( int i =n-1;i>=0 ;i--){

            if(abs(nums[low])>abs(nums[high])){
                ans[i] = nums[low]*nums[low];
                low++;
            }
            else{
                ans[i] = nums[high]*nums[high];
                high--;
            }
        }

        return ans;
    }
};