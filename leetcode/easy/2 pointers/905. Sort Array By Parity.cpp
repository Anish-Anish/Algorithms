905. sort Array By Parity

-->selection sort way


Given an integer array nums, move all the even integers at the beginning of the array followed by all the odd integers.

Return any array that satisfies this condition.
Example 1:

    Input: nums = [3,1,2,4]
    Output: [2,4,3,1]
    Explanation: The outputs [4,2,3,1], [2,4,1,3], and [4,2,1,3] would also be accepted.
    Example 2:

Input: nums = [0]
Output: [0]
 

Constraints:

1 <= nums.length <= 5000
0 <= nums[i] <= 5000c


====================================================

Approach: 2 pointers

class Solution {
public:
    vector<int> sortArrayByParity(vector<int>& nums) {
        
        int n = nums.size();

        int i=0;
            for(int j = 0;j<n;j++){
                if(nums[j]%2 ==0){
                    swap(nums[j],nums[i]);
                        i++;
                }
            }

        return nums;
    }
};


==============================================================================

Think in simple terms (no code yet)

Let the repeated number be X.

Since X appears many times (N times) and the array length is only 2N:

👉 You cannot place all X’s far apart
👉 At least two X’s must be close

🔹 Case Analysis (THIS IS THE KEY)

There are only 3 possible patterns for repeated X:

✅ Case 1: X appears next to itself
[X, X]


Example:

[3, 3, 1, 2]


✔ A[i] == A[i+1]

✅ Case 2: X appears with one gap
[X, _, X]


Example:

[5, 1, 5, 2, 5]


✔ A[i] == A[i+2]

❌ Case 3: X is always separated by 2 or more elements

🚫 IMPOSSIBLE

Why?

🔴 WHY CASE 3 IS IMPOSSIBLE (Simple Proof)

Assume X appears like this:

[X, a, b, X, c, d, X, e, f, X]


That means:

Between every X → at least 2 unique numbers

X appears N times

Unique numbers needed ≥ 2 × (N-1)

But total array size = 2N

❌ This exceeds the array size
❌ Contradiction

So this arrangement cannot exist.

🔹 That’s why the code works