"""
Subset sum equals to target

Given an array arr of n integers and an integer target, determine if there is a
subset of the given array with a sum equal to the given target.

Example 1:
    Input: arr = [1, 2, 7, 3], target = 6
    Output: True
    Explanation: There is a subset (1, 2, 3) with sum 6.

Example 2:
    Input: arr = [2, 3, 5], target = 6
    Output: False
    Explanation: There is no subset with sum 6.

Constraints:
    1 <= n = 100
    1<= arr[i] <= 100
    0<= target <= 5*10^3

Worked example:
    1. For [2, 4, 7] and target 6, take 2 and then 4.
    2. The remaining target reaches zero, so a subset exists.

Source:
https://takeuforward.org/practice/dsa/subset-sum-equals-to-target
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

    Related: Partition equal subset sum.
    """

    # Function to check if there is a subset of arr
    # with sum equal to 'target' using recursion
    def func(self, ind, target, arr):
        # Base cases
        if target == 0:
            return True

        if ind == 0:
            return arr[0] == target

        # Try not to take the current element into subset
        notTaken = self.func(ind - 1, target, arr)

        # Try taking the current element into the
        # subset if it doesn't exceed the target
        taken = False
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr)

        # Return the result
        return notTaken or taken

    # Function to check if there is a subset
    # of 'arr' with sum equal to 'target'
    def isSubsetSum(self, arr, target):
        # Return the result
        return self.func(len(arr) - 1, target, arr)

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Partition equal subset sum.
    """

    # Function to check if there is a subset of arr
    # with sum equal to 'target' using memoization
    def func(self, ind, target, arr, dp):
        # Base cases
        if target == 0:
            return True

        if ind == 0:
            return arr[0] == target

        # Check if the result for this combination of
        # 'ind' and 'target' has already been computed
        if dp[ind][target] != -1:
            return dp[ind][target]

        # Try not taking the current element into subset
        notTaken = self.func(ind - 1, target, arr, dp)

        # Try taking the current element into the
        # subset if it doesn't exceed the target
        taken = False
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr, dp)

        # Return the result
        dp[ind][target] = 1 if notTaken or taken else 0
        return dp[ind][target]

    # Function to check if there is a subset
    # of 'arr' with sum equal to 'target'
    def isSubsetSum(self, arr, target):
        # Initialize a memoization table with -1.
        dp = [[-1 for j in range(target + 1)] for i in range(len(arr))]

        # Return the result
        return self.func(len(arr) - 1, target, arr, dp)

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

    Related: Partition equal subset sum.
    """

    # Function to check if there is a subset
    # of 'arr' with sum equal to 'target'
    def func(self, n, target, arr):
        # Initialize a 2D DP array with dimensions
        # (n x target+1) to store subproblem results
        dp = [[False] * (target + 1) for _ in range(n)]

        # Base case (when target = 0)
        for i in range(n):
            dp[i][0] = True

        # Base case (If the first element of 'arr'
        # is less than or equal to 'target')
        if arr[0] <= target:
            dp[0][arr[0]] = True

        # Fill the DP array iteratively
        for ind in range(1, n):
            for i in range(1, target + 1):
                # If we don't take the current element, the
                # result is the same as the previous row
                notTaken = dp[ind - 1][i]

                # If we take the current element, subtract its
                # value from the target and check the previous row
                taken = False
                if arr[ind] <= i:
                    taken = dp[ind - 1][i - arr[ind]]

                # Store the result in the DP
                # array for the current subproblem
                dp[ind][i] = notTaken or taken

        # The final result is stored in dp[n-1][target]
        return dp[n - 1][target]

    # Function to check if there is a subset
    # of 'arr' with sum equal to 'target'
    def isSubsetSum(self, arr, target):
        # Return the result
        return self.func(len(arr), target, arr)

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

    Related: Partition equal subset sum.
    """

    # Function to check if there is a subset
    # of 'arr' with a sum equal to 'target'
    def func(self, n, target, arr):
        # Initialize an array 'prev' to store
        # the previous row of the DP table
        prev = [False] * (target + 1)

        # Base case: If the target sum is 0, we
        # can always achieve it by taking no elements
        prev[0] = True

        # Base case: If the first element of
        # 'arr' is less than or equal to 'target'
        if arr[0] <= target:
            prev[arr[0]] = True

        # Iterate through the elements of
        # 'arr' and update the DP table
        for ind in range(1, n):
            # Initialize a new array 'cur' to store
            # the current state of the DP table
            cur = [False] * (target + 1)

            # Base case: If the target sum is 0,
            # we can achieve it by taking no elements
            cur[0] = True

            for i in range(1, target + 1):
                # If we don't take the current element, the
                # result is the same as the previous row
                notTaken = prev[i]

                # If we take the current element, subtract its
                # value from the target and check the previous row
                taken = False
                if arr[ind] <= i:
                    taken = prev[i - arr[ind]]

                # Store the result in the current DP
                # table row for the current subproblem
                cur[i] = notTaken or taken

            # Update 'prev' with the current
            # row 'cur' for the next iteration
            prev = cur

        # The final result is stored in prev[target]
        return prev[target]

    # Function to check if there is a subset
    # of 'arr' with sum equal to 'target'
    def isSubsetSum(self, arr, target):
        # Return the result
        return self.func(len(arr), target, arr)

# TC: O(N*target).
# SC: O(target).
