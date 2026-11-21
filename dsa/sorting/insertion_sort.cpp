// Time Complexity: Best: O(n) (already sorted), Average: O(n^2), Worst: O(n^2)
// Space Complexity: O(1) (in-place)
// Stable: Yes
class Solution {
   public:
    vector<int> insertionSort(vector<int>& nums) {
        int n = nums.size();

        for (int i = 0; i < n; i++) {
            int j = i;

            while (j > 0 && nums[j] < nums[j - 1]) {
                swap(nums[j], nums[j - 1]);
                j--;
            }
        }

        return nums;
    }
};


steps:
1. similar to selection sort & bubble sort
2. -----------
   | j  | i  |    i -> 0 to n,  j -> i to 0
   -----------
3. compare & swap 


TC:
    - O(n^2) nested loops
SC:
    - O(1) in-place