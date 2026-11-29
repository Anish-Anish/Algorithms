"""
Count partitions with given difference

Given an array arr of n integers and an integer diff, count the number of ways
to partition the array into two subsets, S1 and S2, such that:

sum(S1) >= sum(S2)

sum(S1) - sum(S2) = diff

Here, sum(S1) and sum(S2) denote the sums of the elements in the respective
subsets.

Return the result modulo 10^9 + 7.

Note: A partition means that the union of S1 and S2 is the original array, and
no element is left out or used twice — every element of the array belongs to
exactly one of the two subsets.

Example 1:
    Input: arr = [1, 1, 2, 3], diff = 1
    Output: 3
    Explanation: The subsets are [1, 2] and [1, 3], [1, 3] and [1, 2], [1, 1, 2]
        and [3].

Example 2:
    Input: arr = [1, 2, 3, 4], diff = 2
    Output: 2
    Explanation: The subsets are [1, 3] and [2, 4], [1, 2, 3] and [4].

Constraints:
    1 <= n <= 200
    0 <= d <= 10^4
    0 <= arr[i] <= 50

Worked example:
    1. For [1, 1, 2, 3] and difference 1, the smaller side must sum to 3.
    2. Choose [3] or pair 2 with either 1. The count is 3.

Source:
https://takeuforward.org/practice/dsa/count-partitions-with-given-difference
"""

diff = 3

MOD = int(1e9 + 7)

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Count subsets with sum K.
    """

    # Modulus value to avoid overflow in calculations.
    mod = int(1e9 + 7)

    def countPartitionsUtil(self, ind, target, arr):
        # Base case: If we are at the first element.
        if ind == 0:
            # If target is 0 and element is also 0, there
            # are 2 ways to achieve this (include or exclude).
            if target == 0 and arr[0] == 0:
                return 2
            # If target is 0 or the element is equal to
            # target, there is 1 way to achieve this.
            if target == 0 or target == arr[0]:
                return 1
            return 0

        # Calculate number of ways not including current element.
        not_taken = self.countPartitionsUtil(ind - 1, target, arr)

        # Calculate the number of ways including
        # the current element (if it can be included).
        taken = 0
        if arr[ind] <= target:
            taken = self.countPartitionsUtil(ind - 1, target - arr[ind], arr)

        # Return the result
        return (not_taken + taken) % self.mod

    def countPartitions(self, n, diff, arr):
        tot_sum = sum(arr)

        # If the total sum minus the difference is negative,
        # or if it is not even, it's not possible to divide
        # the array into two subsets with the given difference.
        if tot_sum - diff < 0 or (tot_sum - diff) % 2 == 1:
            return 0

        # Calculate the target sum for one of the subsets.
        s2 = (tot_sum - diff) // 2

        # Call the helper function to count
        # the number of subsets with sum s2.
        return self.countPartitionsUtil(n - 1, s2, arr)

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

    Related: Count subsets with sum K.
    """

    # Modulus value to avoid overflow in calculations.
    mod = int(1e9 + 7)

    def countPartitionsUtil(self, ind, target, arr, dp):
        # Base case: If we are at the first element.
        if ind == 0:
            # If target is 0 and element is also 0, there
            # are 2 ways to achieve this (include or exclude).
            if target == 0 and arr[0] == 0:
                return 2
            # If target is 0 or the element is equal to
            # target, there is 1 way to achieve this.
            if target == 0 or target == arr[0]:
                return 1
            return 0

        # Return the result if it has already been computed.
        if dp[ind][target] != -1:
            return dp[ind][target]

        # Calculate number of ways not including current element.
        not_taken = self.countPartitionsUtil(ind - 1, target, arr, dp)

        # Calculate the number of ways including
        # the current element (if it can be included).
        taken = 0
        if arr[ind] <= target:
            taken = (
                self.countPartitionsUtil(ind - 1, target - arr[ind], arr, dp)
            )

        # Store and return the result for the current subproblem.
        dp[ind][target] = (not_taken + taken) % self.mod
        return dp[ind][target]

    def countPartitions(self, n, diff, arr):
        tot_sum = sum(arr)

        # If the total sum minus the difference is negative,
        # or if it is not even, it's not possible to divide
        # the array into two subsets with the given difference.
        if tot_sum - diff < 0 or (tot_sum - diff) % 2 == 1:
            return 0

        # Calculate the target sum for one of the subsets.
        s2 = (tot_sum - diff) // 2

        # Initialize the DP table with -1 for memoization.
        dp = [[-1 for _ in range(s2 + 1)] for _ in range(n)]

        # Call the helper function to count
        # the number of subsets with sum s2.
        return self.countPartitionsUtil(n - 1, s2, arr, dp)

# TC: O(N*K).
# SC: O(N*K).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Count subsets with sum K.
    """

    # Function to calculate the number of ways to
    # achieve a target sum with the given numbers.
    def findWays(self, num, tar):
        n = len(num)
        # DP table where dp[i][j] represents the number
        # of ways to get sum j using the first i elements.
        dp = [[0] * (tar + 1) for _ in range(n)]

        # If the first element is 0, we have 2
        # ways to achieve sum 0: by either including
        # or excluding the element.
        if num[0] == 0:
            dp[0][0] = 2
        else:
            dp[0][0] = 1

        # If the first element is not 0 and is less
        # than or equal to target, we have 1 way to
        # achieve the sum equal to that element.
        if num[0] != 0 and num[0] <= tar:
            dp[0][num[0]] = 1

        # Fill the DP table for the rest of the elements.
        for ind in range(1, n):
            for target in range(tar + 1):
                # Number of ways to achieve target sum
                # without using the current element.
                not_taken = dp[ind - 1][target]

                # Number of ways to achieve target
                # sum using the current element.
                taken = 0
                if num[ind] <= target:
                    taken = dp[ind - 1][target - num[ind]]

                # Total ways to achieve target sum with
                # or without including the current element.
                dp[ind][target] = (not_taken + taken) % MOD

        # Return the number of ways to achieve
        # the target sum using all elements.
        return dp[n - 1][tar]

    # Function to count the number of
    # subsets with a given difference.
    def countPartitions(self, n, diff, arr):
        tot_sum = sum(arr)

        # If the difference is more than the total sum
        # or if the difference is not even, return 0.
        if tot_sum - diff < 0 or (tot_sum - diff) % 2 != 0:
            return 0

        # Call the helper function to find the number
        # of subsets with sum (tot_sum - diff) / 2.
        return self.findWays(arr, (tot_sum - diff) // 2)

# TC: O(N*K).
# SC: O(N*K).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Count subsets with sum K.
    """

    # Modulus value to avoid overflow in calculations.
    mod = int(1e9 + 7)

    # Function to calculate the number of subsets
    # with a specific target sum. Uses space optimization
    # to store only the previous state in the DP table.
    def findWays(self, num, tar):
        n = len(num)

        # DP table to store number of ways
        # to achieve a certain target sum.
        prev = [0] * (tar + 1)

        # 2 cases for target 0 when the first
        # element is 0: either pick it or not.
        if num[0] == 0:
            prev[0] = 2

        else:
            prev[0] = 1

        # Initialize the base case for the
        # first element and non-zero target.
        if num[0] != 0 and num[0] <= tar:
            prev[num[0]] = 1

        # Iterate through all elements of the
        # array starting from the second element.
        for ind in range(1, n):
            cur = [0] * (tar + 1)
            for target in range(tar + 1):
                # Number of ways to achieve the target
                # sum without including the current element.
                not_taken = prev[target]

                # Number of ways to achieve the target sum
                # by including the current element.
                taken = 0
                if num[ind] <= target:
                    taken = prev[target - num[ind]]

                # Total ways to achieve the target sum either
                # including or excluding the current element.
                cur[target] = (not_taken + taken) % Solution.mod

            # Update the previous state to the
            # current state for the next iteration.
            prev = cur

        # Return the number of subsets
        return prev[tar]

    def countPartitions(self, n, diff, arr):
        tot_sum = sum(arr)

        # Checking for edge cases
        if tot_sum - diff < 0 or (tot_sum - diff) % 2:
            return 0

        # Calculate the target sum for one subset.
        return self.findWays(arr, (tot_sum - diff) // 2)

# TC: O(N*K).
# SC: O(K).
