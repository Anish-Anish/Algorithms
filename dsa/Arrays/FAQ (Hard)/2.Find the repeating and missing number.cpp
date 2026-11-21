Find the repeating and missing number


Given an integer array nums of size n containing values from [1, n] and 
each value appears exactly once in the array, except for A, which appears twice and B which is missing.

Return the values A and B, as an array of size 2, where A appears in the 0-th index and B in the 1st index.

Note: You are not allowed to modify the original array.


Example 1

    Input: nums = [3, 5, 4, 1, 1]
    Output: [1, 2]

    Explanation: 1 appears two times in the array and 2 is missing from nums

Example 2

    Input: nums = [1, 2, 3, 6, 7, 5, 7]
    Output: [7, 4]

    Explanation: 7 appears two times in the array and 4 is missing from nums.


Example 3

    Input: nums = [6, 5, 7, 1, 8, 6, 4, 3, 2]
    Output: [6, 9]


Constraints

    n == nums.length
    1 <= n <= 105
    n - 2 elements in nums appear exactly once and are valued between [1, n].
    1 element in nums appears twice, and is valued between [1, n].


======================================================

Brute:

Approach: for loops + count


class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& nums) {
        
        int n = nums.size(); 
        int repeating = -1, missing = -1;

        for (int i = 1; i <= n; i++) {
            
            int cnt = 0;
            
            for (int j = 0; j < n; j++) {
                if (nums[j] == i) cnt++;
            }

            if (cnt == 2) repeating = i;
            else if (cnt == 0) missing = i;

            if (repeating != -1 && missing != -1)
                break;
        }
        return {repeating, missing};
    }
};

Observations:
-  iterate nums and check the frequency of the i th element in the array
- after calculating the frequency check it is repeated or not 

TC: O(N^2)

SC: O(1)


======================================================

Better:

Approach: Hashing

* * * when ever a counting is required, think of hashing * * * 
* * * when ever a frequency is required, think of hashing * * *

-- we can use hashmap or array for hashing, here we are using array apporach -- 

class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& nums) {
        
        int n = nums.size(); 
        
        int hash[n + 1] = {0};
        
        for (int i = 0; i < n; i++) {
            hash[nums[i]]++;
        }

        int repeating = -1, missing = -1;
        
        for (int i = 1; i <= n; i++) {
            if (hash[i] == 2) {
                repeating = i;
            } else if (hash[i] == 0) {
                missing = i;
            }

            if (repeating != -1 && missing != -1) {
                break;
            }
        }
        
        return {repeating, missing};
    }
};



--------------------------------------------------------------------------------

optimal - I 

Approach: Using Math equation

Note: Whenever you are using the square of first n natural numbers, use long long to avoid overflow


class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& nums) {
        
        long long n = nums.size(); 

        long long SN = (n * (n + 1)) / 2;       //sum of natural numbers
        
        long long S2N = (n * (n + 1) * (2 * n + 1)) / 6;   //sum of square of natural numbers

        long long S = 0, S2 = 0;

        for (int i = 0; i < n; i++) {
            S += nums[i];   // sum of given array
            S2 += (long long)nums[i] * (long long)nums[i];   // sum of square of given array
        }

        long long val1 = S - SN;  // given arr sum - total arr sum.
        
        long long val2 = S2 - S2N; //given arr sq sum - total arr sq sum => A^2 - B^2

        //Calculate X + Y using X + Y = (X^2 - Y^2) / (X - Y)
        val2 = val2 / val1;

        /* Calculate X and Y from X + Y and X - Y
         X = ((X + Y) + (X - Y)) / 2
         Y = X - (X - Y)*/
        long long x = (val1 + val2) / 2;
        long long y = x - val1;

        return {(int)x, (int)y};
    }
};


TC: O(N) + O(1) = O(N)

    - O(N) for loop to calculate the sum and square of sum
    - O(1) for other operations
SC: O(1)
    - only constant extra space used for variables


-------------------------------------------------------------------------------------


Approach: XOR 

class Solution {
public:
    // Function to find repeating and missing numbers
    vector<int> findMissingRepeatingNumbers(vector<int>& nums) {
        
        // size of the array
        int n = nums.size(); 

        int xr = 0;

        for (int i = 0; i < n; i++) {
            // XOR of all elements in nums
            xr = xr ^ nums[i]; 
            
            // XOR of numbers from 1 to n
            xr = xr ^ (i + 1);  
        }

        // Get the rightmost set bit in xr
        int number = (xr & ~(xr - 1));

        //Group the numbers based on the differentiating bit
        // Number that falls into the 0 group
        int zero = 0; 
        
        // Number that falls into the 1 group
        int one = 0;  

        for (int i = 0; i < n; i++) {
            
            /* Check if nums[i] belongs to the 1 group
            based on the differentiating bit*/
            if ((nums[i] & number) != 0) {
                
                // XOR operation to find numbers in the 1 group
                one = one ^ nums[i];
                
            } else {
                // XOR operation to find numbers in the 0 group
                zero = zero ^ nums[i]; 
            }
        }

        // Group numbers from 1 to n based on differentiating bit
        for (int i = 1; i <= n; i++) {
            
            /* Check if i belongs to the 1 group 
            based on the differentiating bit*/
            if ((i & number) != 0) {
                
                // XOR operation to find numbers in the 1 group
                one = one ^ i; 
                
            } else {
                // XOR operation to find numbers in the 0 group
                zero = zero ^ i; 
            }
        }

        // Count occurrences of zero in nums
        int cnt = 0; 

        for (int i = 0; i < n; i++) {
            if (nums[i] == zero) {
                cnt++;
            }
        }

        if (cnt == 2) {
            /*zero is the repeating number,
            one is the missing number*/
            return {zero, one}; 
        }
        
        /* one is the repeating number, 
        zero is the missing number*/
        return {one, zero}; 
    }
};
