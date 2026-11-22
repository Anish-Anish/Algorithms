"""
Find the smallest divisor

Given an array of integers nums and an integer limit as the threshold value,
find the smallest positive integer divisor such that upon dividing all the
elements of the array by this divisor, the sum of the division results is less
than or equal to the threshold value.

After dividing each element by the chosen divisor, take the ceiling of the
result (i.e., round up to the next whole number).

Example 1:
    Input: nums = [1, 2, 3, 4, 5], limit = 8
    Output: 3
    Explanation:
        We can get a sum of 15(1 + 2 + 3 + 4 + 5) if we choose 1 as a divisor.
        The sum is 9(1 + 1 + 2 + 2 + 3) if we choose 2 as a divisor. Upon
        dividing all the elements of the array by 3, we get 1,1,1,2,2
        respectively. Now, their sum is equal to 7 <= 8 i.e. the threshold
        value. So, 3 is the minimum possible answer.

Example 2:
    Input: nums = [8,4,2,3], limit = 10
    Output: 2
    Explanation:
        If we choose 1, we get 17 as the sum. If we choose 2, we get 9 (4+2+1+2)
        <= 10 as the answer. So, 2 is the answer.

Constraints:
    1 <= nums.length <= 5 * 10^4
    1 <= nums[i] <= 10^6
    nums.length <= limit <= 10^6

Worked example:
    1. For nums = [1, 2, 5, 9] and limit = 6, divisor 4 gives ceiling sum 7.
    2. Divisor 5 gives 1 + 1 + 1 + 2 = 5. The smallest feasible divisor is 5.

Source: https://takeuforward.org/practice/dsa/find-the-smallest-divisor
"""

import math

# =====================================================
# Linear Search:
# Approach: Try divisors in order and sum rounded-up quotients.
# Pattern: Small bounds let you test each possible divisor directly.


class SolutionLinearSearch:
    """
    Steps:
    - For each divisor, sum the ceiling of every quotient.
    - Return the first divisor with total at most the limit.

    Related: Koko eating bananas.
    """

    # Function to find the smallest divisor
    def smallestDivisor(self, nums, limit):
        # Size of array
        n = len(nums)

        # Find the maximum element in nums
        maxi = max(nums)

        # Find the smallest divisor
        for d in range(1, maxi + 1):
            sum = 0

            # Calculate the sum of ceil
            # (nums[i] / d) for all elements
            for num in nums:
                sum += math.ceil(num / d)

            # Check if the sum is <= limit
            if sum <= limit:
                return d

        # Return -1 if no valid divisor found
        return -1

# TC: O(n * max(nums)).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Binary search on the divisor with a ceiling-sum check.
# Pattern: A bigger divisor never increases the rounded-up sum.


class Solution:
    """
    Steps:
    - Test a midpoint divisor using the sum of rounded-up quotients.
    - Keep searching left when the total fits, or move right when it is too big.

    Related: Koko eating bananas.
    """

    # Helper function to find the
    # summation of division values
    def sumByD(self, nums, limit):
        # Size of array
        n = len(nums)

        # Find the summation of division values
        sum_val = 0
        for num in nums:
            sum_val += math.ceil(num / limit)
        return sum_val

    # Function to find the smallest divisor
    def smallestDivisor(self, nums, limit):
        n = len(nums)
        if n > limit:
            return -1

        # Initialize binary search bounds
        low = 1
        high = max(nums)

        # Apply binary search
        while low <= high:
            mid = (low + high) // 2
            if self.sumByD(nums, mid) <= limit:
                high = mid - 1
            else:
                low = mid + 1
        # Return the answer
        return low

# TC: O(n log(max(nums) + 1)).
# SC: O(1).
