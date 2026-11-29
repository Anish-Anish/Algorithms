"""
Maximum sum of non adjacent elements

Given an integer array nums of size n. Return the maximum sum possible using the
elements of nums such that no two elements taken are adjacent in nums.

Example 1:
    Input: nums = [1, 2, 4]
    Output: 5
    Explanation:
        [1, 2, 4], the underlined elements are taken to get the maximum sum.

Example 2:
    Input: nums = [2, 1, 4, 9]
    Output: 11
    Explanation:
        [2, 1, 4, 9], the underlined elements are taken to get the maximum sum.

Constraints:
    n == nums.length
    1 <= n <= 10^5
    0 <= nums[i] <= 1000

Worked example:
    1. For [2, 7, 9, 3, 1], choose 2, 9, and 1.
    2. Those positions are nonadjacent and total 12.

Source:
https://takeuforward.org/practice/dsa/maximum-sum-of-non-adjacent-elements
"""

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Frog jump with K distances.
    """

    # Function to solve the problem using recursion
    def func(self, ind, arr):
        # Base cases
        if ind == 0:
            return arr[ind]
        if ind < 0:
            return 0

        # Choosing the current element
        pick = arr[ind] + self.func(ind - 2, arr)

        # Skipping the current element
        nonPick = 0 + self.func(ind - 1, arr)

        # Return the maximum
        return max(pick, nonPick)

    # Function to calculate the maximum
    # sum of non-adjacent elements
    def nonAdjacent(self, nums):
        ind = len(nums) - 1

        # Return the maximum sum
        return self.func(ind, nums)

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Frog jump with K distances.
    """

    # Function to solve the problem using memoization
    def func(self, ind, arr, dp):
        # Base cases
        if ind == 0:
            return arr[ind]
        if ind < 0:
            return 0

        # Check if the result for 'ind'
        # has already been computed
        if dp[ind] != -1:
            return dp[ind]

        # Choosing the current element
        pick = arr[ind] + self.func(ind - 2, arr, dp)

        # Skipping the current element
        nonPick = self.func(ind - 1, arr, dp)

        # Store the result in dp
        # array and return the maximum
        dp[ind] = max(pick, nonPick)
        return dp[ind]

    # Function to calculate the maximum
    # sum of non-adjacent elements
    def nonAdjacent(self, nums):
        ind = len(nums) - 1

        # Initialize the dp array with -1
        dp = [-1] * (ind + 1)

        # Return the maximum sum
        return self.func(ind, nums, dp)

# TC: O(N).
# SC: O(N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Frog jump with K distances.
    """

    # Function to calculate the maximum
    # sum of nonAdjacent elements
    def nonAdjacent(self, nums):
        n = len(nums)
        dp = [0] * n

        # Base case
        dp[0] = nums[0]

        # Iterate through the elements of the array
        for i in range(1, n):

            # Calculate maximum value by either picking
            # the current element or not picking it
            pick = nums[i]
            if i > 1:
                pick += dp[i - 2]
            nonPick = dp[i - 1]

            # Store the maximum value in dp array
            dp[i] = max(pick, nonPick)

        # The last element of the dp array
        # will contain the maximum sum
        return dp[-1]

# TC: O(N).
# SC: O(N).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Frog jump with K distances.
    """

    # Function to calculate the maximum
    # sum of nonAdjacent elements
    def nonAdjacent(self, nums):
        n = len(nums)
        prev = nums[0]
        prev2 = 0

        for i in range(1, n):
            # Maximum sum if we pick current element
            pick = nums[i]

            if i > 1:
                # Add the maximum sum two elements ago
                pick += prev2
            # Maximum sum if we don't pick current element
            nonPick = 0 + prev

            # Maximum at the current element
            cur_i = max(pick, nonPick)

            prev2 = prev
            prev = cur_i

        # Return the maximum sum
        return prev

# TC: O(N).
# SC: O(1).
