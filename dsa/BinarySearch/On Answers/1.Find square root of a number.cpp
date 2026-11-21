Find square root of a number

Given a positive integer n. Find and return its square root. 
If n is not a perfect square, then return the floor value of sqrt(n).

Example 1

    Input: n = 36
    Output: 6

    Explanation: 6 is the square root of 36.

Example 2

    Input: n = 28
    Output: 5

    Explanation: The square root of 28 is approximately 5.292. So, the floor value will be 5.

Constraints

 0 <= n <= 2^31 - 1

----------------------------------------------------------------

Brute:

Approach: Linear Search


class Solution {
public: 
    int floorSqrt(int n) {
        int ans = 0;
        
        for (int i = 1; i <= n; i++) {
            long long val = 1LL * i * i;

            if (val <= (long long)n) {
                ans = i;
            } else {
                break;
            }
        }
        
        return ans;
    }
};


----------------------------------------------------------------

Optimal:

Approach: Binary Search 

 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
|    IMPORTANT TIP FOR BS PROBLEM:                                         |
|    - If we know the range lets say given number is 42                   |
|      then we are sure that the answer is in the range [0, 42]            |
|      then if they asked to find min, max                                 |
|    - then in this case we can use BS                                     |
 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 




low = 1, high = 20
mid = 10

1   2   3   4   5   6   7   8   9  [10] ... 20
                                    ↑
                                   mid

mid^2 = 100 > 20 ❌


Too big → move LEFT

high = 9
------------------------
Iteration 2
low = 1, high = 9
mid = 5

1   2   3   4  [5]   6   7   8   9
                ↑
               mid

mid^2 = 25 > 20 ❌
Too big → move LEFT

high = 4

------------------------
🔄 Iteration 3
low = 1, high = 4
mid = 2

1  [2]   3   4
    ↑
   mid

mid^2 = 4 <= 20 ✅

------------------------
Iteration 4
low = 3, high = 4
mid = 3

3  [3]   4
    ↑
   mid

mid^2 = 9 <= 20 ✅

👉 Valid → go RIGHT

low = 4

------------------------
🔄 Iteration 5
low = 4, high = 4
mid = 4

4  [4]
    ↑
   mid

mid^2 = 16 <= 20 ✅

👉 Valid → go RIGHT

low = 5
❌ Loop Ends
low = 5, high = 4  → STOP



-----------------

because of that we are returning high

-----------------



class Solution {
   public:
    int floorSqrt(int n) {
        int low = 1;
        int high = n;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            long long square = mid * mid;

            if (square <= (long long)n) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return high;
    }
};




TC: O(log n)

Sc: O(1)