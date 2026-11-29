"""
Combination Sum III

Determine all possible set of k numbers that can be added together to equal n
while meeting the following requirements:

There is only use of numerals 1 through 9.
A single use is made of each number.

Return list of every feasible combination that is allowed. The combinations can
be returned in any order, but the list cannot have the same combination twice.

Example 1:
    Input: k = 3 , n = 7
    Output: [ [1, 2, 4] ]
    Explanation:
        1 + 2 + 4 = 7
        There are no other valid combinations.

Example 2:
    Input: k = 3, n = 9
    Output: [[1, 2, 6],[1, 3, 5],[2, 3, 4]]
    Explanation:
        1 + 2 + 6 = 9
        1 + 3 + 5 = 9
        2 + 3 + 4 = 9
        There are no other valid combinations.

Constraints:
    2 <= k <= 9
    1 <= n <= 60

Worked example:
    1. For k = 3 and target 7, choose 1, then 2, leaving 4 for the last digit.
    2. The digits stay distinct and increasing. The combination is [1, 2, 4].

Source: https://takeuforward.org/practice/dsa/combination-sum-iii
"""

# =====================================================
# Solution:
# Approach: Backtrack through increasing digits with a remaining target.
# Pattern: An increasing next digit prevents reuse and reordered copies.


class Solution:
    """
    Steps:
    - Try the next digit from the allowed lower bound through 9.
    - Subtract it and move the lower bound above it.
    - Save only a path of exactly k digits summing to the target.

    Related: Combination Sum.
    """

    def func(self, sum, last, nums, k, ans):
        # If the sum is zero and the number of elements is k
        if sum == 0 and len(nums) == k:
            # Add the current combination to the answer
            ans.append(list(nums))
            return
        # If the sum is less than or equal to zero or the number of elements
        # exceeds k
        if sum <= 0 or len(nums) > k:
            return

        # Iterate from the last number to 9
        for i in range(last, 10):
            # If the current number is less than or equal to the sum
            if i <= sum:
                # Add the number to the current combination
                nums.append(i)
                # Recursive call with updated sum and next number
                self.func(sum - i, i + 1, nums, k, ans)
                # Remove the last number to backtrack
                nums.pop()
            else:
                # If the number is greater than the sum, break the loop
                break

    def combinationSum3(self, k, n):
        ans = []
        nums = []
        # Call the recursive function with initial parameters
        self.func(n, 1, nums, k, ans)
        return ans

# TC: Exponential search over nine digits.
# SC: O(9) stack and path, excluding output.
