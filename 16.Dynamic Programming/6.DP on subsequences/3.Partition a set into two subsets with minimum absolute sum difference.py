"""
Partition a set into two subsets with minimum absolute sum difference

Given an array arr of n integers, partition the array into two subsets such that
the absolute difference between their sums is minimized.

Example 1:
    Input: arr = [1, 7, 14, 5]
    Output: 1
    Explanation: The array can be partitioned as [1, 7, 5] and [14], with an
        absolute difference of 1.

Example 2:
    Input: arr = [3, 1, 6, 2, 2]
    Output: 0
    Explanation: The array can be partitioned as [3, 2, 2] and [6, 1], with an
        absolute difference of 0.

Constraints:
    1 <= n * sum of array elements <= 10^6
    0 < arr[i] <= 10^4

Worked example:
    1. For [1, 2, 6], the closest split to half of nine is 3 and 6.
    2. Their absolute difference is 3.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Dynamic Programming / DP on subsequences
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

    # Function to solve the subset sum problem recursively
    def func(self, ind, target, arr):
        # Base case: If the target sum is 0, return true
        if target == 0:
            return True

        # Base case: If we have considered all elements
        # and the target is still not 0, return false
        if ind == 0:
            return arr[0] == target

        # Exclude the current element
        not_taken = self.func(ind - 1, target, arr)

        # Include the current element
        # if it doesn't exceed the target
        taken = False
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr)

        # Return the result
        return not_taken or taken

    # Function to find the minimum absolute
    # difference between two subset sums
    def minDifference(self, arr, n):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        mini = float('inf')
        for i in range(tot_sum + 1):
            if self.func(n - 1, i, arr):
                diff = abs(i - (tot_sum - i))
                mini = min(mini, diff)

        return mini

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

    # Function to solve the subset sum problem
    def func(self, ind, target, arr, dp):
        # Base case: If the target sum is 0, return true
        if target == 0:
            dp[ind][target] = True
            return True

        # Base case: If we have considered all elements
        # and the target is still not 0, return false
        if ind == 0:
            dp[ind][target] = (arr[0] == target)
            return dp[ind][target]

        # If the result for this state is
        # already calculated, return it
        if dp[ind][target] != -1:
            return dp[ind][target]

        # Exclude the current element
        not_taken = self.func(ind - 1, target, arr, dp)

        # Include the current element if
        # it doesn't exceed the target
        taken = False
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr, dp)

        # Return the result
        dp[ind][target] = not_taken or taken
        return dp[ind][target]

    # Function to find the minimum absolute
    # difference between two subset sums
    def minDifference(self, arr, n):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        # Initialize a DP table to store the
        # results of the subset sum problem
        dp = [[-1 for _ in range(tot_sum + 1)] for _ in range(n)]

        # Calculate the subset sum for each
        # possible sum from 0 to the total sum
        for i in range(tot_sum + 1):
            dummy = self.func(n - 1, i, arr, dp)

        mini = float('inf')
        for i in range(tot_sum + 1):
            if dp[n - 1][i] == True:
                diff = abs(i - (tot_sum - i))
                mini = min(mini, diff)

        return mini

# TC: O(N*sum).
# SC: O(N*sum).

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

    # Function to find the minimum absolute
    # difference between two subset sums
    def minDifference(self, arr, n):
        totSum = sum(arr)

        # Initialize a DP table to store the
        # results of the subset sum problem
        dp = [[False] * (totSum + 1) for _ in range(n)]

        # Base case: If no elements are
        # selected (sum is 0), it's a valid subset
        for i in range(n):
            dp[i][0] = True

        # Initialize the first row based
        # on the first element of the array
        if arr[0] <= totSum:
            dp[0][arr[0]] = True

        # Fill in the DP table using bottom-up approach
        for ind in range(1, n):
            for target in range(1, totSum + 1):
                # Exclude the current element
                notTaken = dp[ind - 1][target]

                # Include the current element if
                # it doesn't exceed the target
                taken = False
                if arr[ind] <= target:
                    taken = dp[ind - 1][target - arr[ind]]

                dp[ind][target] = notTaken or taken

        mini = float('inf')
        for i in range(totSum + 1):
            if dp[n - 1][i]:
                # Calculate the absolute difference
                # between two subset sums
                diff = abs(i - (totSum - i))
                mini = min(mini, diff)

        return mini

# TC: O(N * totSum).
# SC: O(N * totSum).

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

    # Function to find the minimum absolute
    # difference between two subset sums
    def minDifference(self, arr, n):
        totSum = sum(arr)

        # Initialize a boolean vector 'prev' to
        # represent the previous row of the DP table
        prev = [False] * (totSum + 1)
        prev[0] = True

        # Initialize the first row based
        # on the first element of the array
        if arr[0] <= totSum:
            prev[arr[0]] = True

        # Fill in the DP table using bottom-up approach
        for ind in range(1, n):
            # Initialize a boolean vector 'cur' to
            # represent the current row of the DP table
            cur = [False] * (totSum + 1)
            cur[0] = True

            for target in range(1, totSum + 1):
                # Exclude the current element
                notTaken = prev[target]

                # Include the current element if
                # it doesn't exceed the target
                taken = False
                if arr[ind] <= target:
                    taken = prev[target - arr[ind]]

                cur[target] = notTaken or taken

            # Set 'cur' as the 'prev' for the next iteration
            prev = cur

        mini = float('inf')
        for i in range(totSum + 1):
            if prev[i]:
                # Calculate the absolute
                # difference between two subset sums
                diff = abs(i - (totSum - i))
                mini = min(mini, diff)

        return mini

# TC: O(N*sum).
# SC: O(sum).
