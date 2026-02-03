// Time Complexity: Best: O(n log n), Average: O(n log n), Worst: O(n log n)
// Space Complexity: O(n) auxiliary (temporary vector used during merge)
// Stable: Yes
class Solution {
private:
    void merge(vector<int>& nums, int low, int mid, int midPlusOne, int high) {
        int i = low;           
        int j = midPlusOne;   

        vector<int> temp;

        while (i <= mid && j <= high) {
            if (nums[i] > nums[j]) {
                temp.push_back(nums[j++]);
            } else {
                temp.push_back(nums[i++]);
            }
        }

        while (i <= mid) {
            temp.push_back(nums[i++]);
        }

        while (j <= high) {
            temp.push_back(nums[j++]);
        }

        for (int k = low; k <= high; k++) {
            nums[k] = temp[k - low];
        }
    }

    void mergeSortHelper(vector<int>& nums, int low, int high) {
        if (low >= high) return;

        int mid = low + (high - low) / 2;

        mergeSortHelper(nums, low, mid);
        mergeSortHelper(nums, mid + 1, high);

        merge(nums, low, mid, mid + 1, high);
    }

public:
    vector<int> mergeSort(vector<int>& nums) {
        mergeSortHelper(nums, 0, nums.size() - 1);
        return nums;
    }
};



steps:

1. merge i -> mid, j -> high
2. -----------------------
   | i | mid | j | high |
   -----------------------
3. compare & push to temp


TC:
    best: O(n log n) due to divide & merge
    average: O(n log n) due to divide & merge
    worst: O(n log n) due to divide & merge
SC:
    - O(n) auxiliary for temp vector