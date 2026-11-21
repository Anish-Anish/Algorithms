// Time Complexity: Best: O(n) (already sorted), Average: O(n^2), Worst: O(n^2)
// Space Complexity: O(1) (in-place)
// Stable: Yes
class Solution {
public:
    vector<int> bubbleSort(vector<int>& nums) {

        int n = nums.size();

        for(int i =n-1;i>0;i--){
            for(int j=0;j<=i;j++){
                if(nums[j]>nums[j+1]) swap(nums[j],nums[j+1]);
            }
        }

        return nums;
    }
};



steps:

1. bubble up the largest element
2. -------- 
   | j | i |  i = n-1 -> 1 ,  j -> 0 to i
   --------
3. compare [j, j+1] & swap adjacent elements
4. swap inside inner loop


TC:
    - O(n^2) nested loops
SC:
    - O(1) in-place