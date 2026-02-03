1390. Four Divisors

Given an integer array nums, return the sum of divisors of the integers in that array that have exactly four divisors.
 If there is no such integer in the array, return 0.


Example 1:
    Input: nums = [21,4,7]
    Output: 32
    Explanation: 
        21 has 4 divisors: 1, 3, 7, 21
        4 has 3 divisors: 1, 2, 4
        7 has 2 divisors: 1, 7
        The answer is the sum of divisors of 21 only.

Example 2:
    Input: nums = [21,21]
    Output: 64

Example 3:
    Input: nums = [1,2,3,4,5]
    Output: 0
 

Constraints:

    1 <= nums.length <= 104
    1 <= nums[i] <= 105

=====================================================

prime factorization approach:

class Solution {
public:
    int sumFourDivisors(vector<int>& nums) {
        int ans = 0;

        for (int x : nums) {
            unordered_map<int, int> factors;
            int temp = x;

            for (int p = 2; p * p <= temp; p++) {
                while (temp % p == 0) {
                    factors[p]++;
                    temp /= p;
                }
            }
            if (temp > 1) factors[temp]++;

            // Count divisors
            int divCount = 1;
            for (auto& it : factors)
                divCount *= (it.second + 1);

            if (divCount == 4) {
                int sum = 1;
                for (auto& it : factors) {
                    int p = it.first;
                    int e = it.second;
                    int curr = 1;
                    int power = 1;
                    for (int i = 0; i < e; i++) {
                        power *= p;
                        curr += power;
                    }
                    sum *= curr;
                }
                ans += sum;
            }
        }

        return ans;
    }
};


steps:
1. prime factorization of each number
2. count divisors using formula
3. if divisors == 4, calculate sum of divisors using formula

TC:
    - O(n * sqrt(m))) where n is size of nums & m is max element in nums
SC:
    - O(k) where k is number of unique prime factors of a number