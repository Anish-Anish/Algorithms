// Time Complexity: Best: O(n^2), Average: O(n^2), Worst: O(n^2)
// Space Complexity: O(1) (in-place)
// Stable: No
class Solution {
   public:
    vector<int> selectionSort(vector<int>& nums) {
        int n = nums.size();

        for (int i = 0; i < n - 1; i++) {
            int mini = i;

            for (int j = i + 1; j < n; j++) {
                if (nums[mini] > nums[j]) mini = j;
            }

            if (mini != i) swap(nums[i], nums[mini]);
        }

        return nums;
    }
};



steps:
1. mini select insert
2. --------
   | i | j |  i -> n-1,  j -> i+1 -> n
   --------

3.  swap after iteration


TC:
    - O(n^2) nested loops
SC:
    - O(1) in-place