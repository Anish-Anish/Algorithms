"""
Target sum

Given an array nums of n integers and an integer target, build an expression
using the integers from nums where each integer can be prefixed with either a
'+' or '-' sign.

The goal is to achieve the target sum by evaluating all possible combinations of
these signs.

Determine the number of ways to achieve the target sum and return your answer
with modulo 10^9+7.

Example 1:
    Input: nums = [1, 2, 7, 1, 5], target = 4
    Output: 2
    Explanation: There are 2 ways to assign symbols to make the sum of nums be
        target 4.
        +1 + 2 + 7 - 1 - 5 = 4
        -1 + 2 + 7 + 1 - 5 = 4

Example 2:
    Input: nums = [1], target = 1
    Output: 1
    Explanation: There is only one way to assign symbols to make the sum of nums
        be target 1.

Constraints:
    1 <= n <= 100
    0 <= nums[i] <= 1000
    0 <= sum(A[i]) <= 10^4
    -1000 <= target <= 1000

Worked example:
    1. For [1, 1, 1] and target 1, use two plus signs and one minus sign.
    2. The minus sign can be placed at any of three indices.

Source:
https://takeuforward.org/practice/dsa/target-sum
"""

MOD = int(1e9 + 7)

target = 3

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Minimum coins.
    """

    # Function to count partitions of the
    # array into subsets with a given target sum
    def func(self, ind, target, arr):
        # Base case
        if ind == 0:
            # Include or exclude the element
            if target == 0 and arr[0] == 0:
                return 2
            # One way to partition
            if target == 0 or target == arr[0]:
                return 1
            return 0

        # Calculate the number of ways
        # without taking the current element
        notTaken = self.func(ind - 1, target, arr)

        # Calculate the number of ways
        # by taking the current element
        taken = 0
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr)

        # Return the sum of ways
        return notTaken + taken

    # Function to count the number of
    # ways to achieve the target sum
    def targetSum(self, n, target, nums):
        totSum = sum(nums)

        # Not possible to achieve the target sum
        if totSum - target < 0:
            return 0
        # The difference between the total
        # sum and target sum must be even
        if (totSum - target) % 2 == 1:
            return 0

        # Calculate the required sum for each subset
        s2 = (totSum - target) // 2


        # Return the result
        return self.func(n - 1, s2, nums)

# SC: O(N).

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Minimum coins.
    """

    # Function to count partitions of the
    # array into subsets with a given target sum
    def func(self, ind, target, arr, dp):
        # Base case
        if ind == 0:
            # Include or exclude the element
            if target == 0 and arr[0] == 0:
                return 2
            # One way to partition
            if target == 0 or target == arr[0]:
                return 1
            return 0

        # If the result for this index and target
        # sum is already calculated, return it
        if dp[ind][target] != -1:
            return dp[ind][target]

        # Calculate the number of ways
        # without taking the current element
        notTaken = self.func(ind - 1, target, arr, dp)

        # Calculate the number of ways
        # by taking the current element
        taken = 0
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr, dp)

        # Store the sum of ways in
        # the DP array and return it
        dp[ind][target] = (notTaken + taken) % (10**9 + 7)
        return dp[ind][target]

    # Function to count the number of
    # ways to achieve the target sum
    def targetSum(self, n, target, nums):
        totSum = sum(nums)

        # Not possible to achieve the target sum
        if totSum - target < 0:
            return 0
        # The difference between the total
        # sum and target sum must be even
        if (totSum - target) % 2 == 1:
            return 0

        # Calculate the required sum for each subset
        s2 = (totSum - target) // 2

        # Initialize DP table
        dp = [[-1] * (s2 + 1) for _ in range(n)]

        # Return the result
        return self.func(n - 1, s2, nums, dp)

# TC: O(N*target).
# SC: O(N*target).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Minimum coins.
    """

    # Function to count partitions of the
    # array into subsets with a given target sum
    def func(self, arr, target):
        n = len(arr)
        dp = [[0] * (target + 1) for _ in range(n)]

        if arr[0] == 0:
            # 2 cases - pick and not pick
            dp[0][0] = 2
        else:
            # 1 case - not pick
            dp[0][0] = 1

        if arr[0] != 0 and arr[0] <= target:
            # 1 case - pick
            dp[0][arr[0]] = 1

        for ind in range(1, n):
            for tar in range(target + 1):
                notTaken = dp[ind - 1][tar]

                taken = 0
                if arr[ind] <= tar:
                    taken = dp[ind - 1][tar - arr[ind]]

                dp[ind][tar] = (notTaken + taken) % MOD
        return dp[n - 1][target]

    # Function to count the number of
    # ways to achieve the target sum
    def targetSum(self, n, target, nums):
        totSum = sum(nums)

        # Checking for edge cases
        if totSum - target < 0 or (totSum - target) % 2 != 0:
            # Not possible to achieve target sum
            return 0

        return self.func(nums, (totSum - target) // 2)

# TC: O(N*target).
# SC: O(N*target).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Minimum coins.
    """

    mod = int(1e9 + 7)

    # Function to count partitions of the
    # array into subsets with a given target sum
    def func(self, num, target):
        n = len(num)
        prev = [0] * (target + 1)

        if num[0] == 0:
            # 2 cases - pick and not pick
            prev[0] = 2
        else:
            # 1 case - not pick
            prev[0] = 1

        if num[0] != 0 and num[0] <= target:
            # 1 case - pick
            prev[num[0]] = 1

        for ind in range(1, n):
            cur = [0] * (target + 1)
            for tar in range(target + 1):
                # Number of ways without taking the current element
                notTaken = prev[tar]

                taken = 0
                if num[ind] <= tar:
                    # Number of ways by taking current element
                    taken = prev[tar - num[ind]]

                # Total number of ways for current sum
                cur[tar] = (notTaken + taken) % self.mod

            # Update previous DP state for the next iteration
            prev = cur

        # Return the number of ways
        return prev[target]


    # Function to count the number of
    # ways to achieve the target sum
    def targetSum(self, n, target, nums):
        totSum = sum(nums)

        # Checking for edge cases
        if totSum - target < 0 or (totSum - target) % 2 != 0:
            # Not possible to achieve target sum
            return 0

        return self.func(nums, (totSum - target) // 2)

# TC: O(N*Target).
# SC: O(Target).
