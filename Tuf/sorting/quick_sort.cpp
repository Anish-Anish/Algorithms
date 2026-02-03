// Time Complexity: Best: O(n log n), Average: O(n log n), Worst: O(n^2)
// Space Complexity: O(log n) average recursion depth, O(n) worst-case
// Stable: No


class Solution {
   private:
    int partition(vector<int>& nums, int low, int high) {
        int pivot = nums[low];
        int i = low;
        int j = high;

        while (i < j) {
            while (nums[i] <= pivot && i < high) {
                i++;
            }
            while (nums[j] > pivot && j > low) {
                j--;
            }

            if (i < j) {
                swap(nums[i], nums[j]);
            }
        }

        swap(nums[low], nums[j]);
        return j;
    }

   private:
    void qs(vector<int>& nums, int start, int end) {
        if (start < end) {
            int pindex = partition(nums, start, end);

            qs(nums, start, pindex - 1);
            qs(nums, pindex + 1, end);
        }
    }

   public:
    vector<int> quickSort(vector<int>& nums) {
        int n = nums.size();
        qs(nums, 0, n - 1);

        return nums;
    }
};



steps:
1. choose pivot 
2. -------------------
   | i  <= pivot > j |
   -------------------
3. move i & j towards each other & swap i & j 
4. swap pivot with j


TC:
    best & average: O(n log n)
    worst: O(n^2) (already sorted or reverse sorted)
SC:
    - O(log n) average recursion depth, O(n) worst-case