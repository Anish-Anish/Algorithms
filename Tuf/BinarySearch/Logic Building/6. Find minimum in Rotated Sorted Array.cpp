Find minimum in Rotated Sorted Array

Given an integer array nums of size N, sorted in ascending order with distinct values,
and then rotated an unknown number of times (between 1 and N), 
find the minimum element in the array.

Example 1

    Input : nums = [4, 5, 6, 7, 0, 1, 2, 3]
    Output: 0
    Explanation: Here, the element 0 is the minimum element in the array.

Example 2

    Input : nums = [3, 4, 5, 1, 2]
    Output: 1
    Explanation:Here, the element 1 is the minimum element in the array.

Example 3

    Input : nums = [4, 5, 6, 7, -7, 1, 2, 3]
    Output: -7


Constraints

    n == nums.length
    1 <= n <= 10^4
    -10^4 <= nums[i] <= 10^4
    All the integers of nums are unique.
    nums is sorted and rotated between 1 and n times.

----------------------------------------------------------------


Brute:

Approach: linear search 


-----------------------------------------------------------------

Optimal:

Approach: Binary Search 

 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
|    key Takeaway:                                                       |
|    - eliminate the left or right half                                  |  
|    - start of the sorted part will always have the minimum element     |
|    - no need to compare the exact match of the element.                |
 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

class Solution {
   public:
    int findMin(vector<int>& arr) {
        int low = 0, high = arr.size() - 1;

        int ans = INT_MAX;
        while (low <= high) {
            int mid = (low + high) / 2;
            if (arr[low] <= arr[mid]) {
                ans = min(ans, arr[low]);

                low = mid + 1;
            } else {
                ans = min(ans, arr[mid]);

                high = mid - 1;
            }
        }
        return ans;
    }
};


TC: O(logN)
SC: O(1)


====================================================================================
            MOUNTAIN PEAK FINDING LARGEST IN ROTATED SORTED ARRAY
====================================================================================

In a mountain array with peak index i, any element at index 
with index less than i would obey arr[index] < arr[index + 1]. 
Furthermore, any index greater than or equal to i would follow the 
rule arr[index] > arr[index + 1] (and not obey arr[index] < arr[index + 1]).

A scenario like this where our task is to search 
for an element i from a given range (l, r) 
where all values smaller than i satisfy a certain condition 
and all values greater than or equal to i do not satisfy it (or vice-versa) 
can be solved optimally with a binary search algorithm.


Normal Binary Search
You compare with a target:

nums[mid] == target
nums[mid] < target
nums[mid] > target

✅ Here (Mountain / Peak problems)

👉 There is NO target

So instead, you ask:

“Which side of the array has the answer?”

[1, 3, 5, 7, 6, 4, 2]
       ↑ peak

        Split mentally:

Left side → strictly increasing 📈

Right side → strictly decreasing 📉

🤯 Why this works?

Case 1:
nums[mid] < nums[mid + 1]

👉 You are on the increasing slope

1   3   5   7
        ↑ mid
            ↑ mid+1

➡️ Peak is on the right side


Case 2:
nums[mid] > nums[mid + 1]

👉 You are on the decreasing slope OR at peak

7   6   4
↑ mid
    ↑ mid+1

➡️ Peak is on the left side (including mid)


🔥 So the binary search becomes:
if(nums[mid] < nums[mid + 1])
    low = mid + 1;
else
    high = mid;


====================================================================================
🧠 How to think of this pattern

Instead of thinking:

❌ “Find target”

Think:

✅ “Find the boundary where increasing → decreasing”
====================================================================================