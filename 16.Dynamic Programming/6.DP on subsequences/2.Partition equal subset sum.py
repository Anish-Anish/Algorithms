"""
Partition equal subset sum

Given an array arr of n integers, return true if the array can be partitioned
into two subsets such that the sum of elements in both subsets is equal else
return false.

Example 1:
    Input: arr = [1, 10, 21, 10]
    Output: True
    Explanation: The array can be partitioned as [1, 10, 10] and [21].

Example 2:
    Input: arr = [1, 2, 3, 5]
    Output: False
    Explanation: The array cannot be partitioned into equal sum subsets.

Constraints:
    1 <= n <= 100
    1 <= arr[i] <= 1000
    n*sum of elements <= 10^5

Worked example:
    1. For [1, 2, 3], the total is six.
    2. Choose [3] for half and leave [1, 2] for the other half.

Source:
https://takeuforward.org/practice/dsa/partition-equal-subset-sum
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

    Related: Subset sum equals to target.
    """

    # Function to check if it's possible to partition
    # the array into two subsets with equal sum
    def func(self, ind, target, arr):
        # Base case: If the target sum
        # is 0,we found a valid partition
        if target == 0:
            return True

        # Base case: If we have considered all elements
        # and the target is still not 0, return false
        if ind == 0:
            return arr[0] == target

        # Exclude the current element
        not_taken = self.func(ind - 1, target, arr)

        # Include the current element if
        # it doesn't exceed the target
        taken = False
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr)

        # Return the result
        return not_taken or taken

    # Function to check if the array can be
    # partitioned into two equal subsets
    def equalPartition(self, n, arr):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        # If the total sum is odd, it cannot be
        # partitioned into two equal subsets
        if tot_sum % 2 == 1:
            return False
        else:
            k = tot_sum // 2
            # Return the result
            return self.func(n - 1, k, arr)

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Subset sum equals to target.
    """

    # Function to check if it's possible to partition
    # the array into two subsets with equal sum
    def func(self, ind, target, arr, dp):
        # Base case: If the target sum
        # is 0,we found a valid partition
        if target == 0:
            return True

        # Base case: If we have considered all elements
        # and the target is still not 0, return false
        if ind == 0:
            return arr[0] == target

        # If the result for this state
        # is already calculated, return it
        if dp[ind][target] != -1:
            return dp[ind][target] == 1

        # Exclude the current element
        not_taken = self.func(ind - 1, target, arr, dp)

        # Include the current element if
        # it doesn't exceed the target
        taken = False
        if arr[ind] <= target:
            taken = self.func(ind - 1, target - arr[ind], arr, dp)

        # Store the result and return it
        dp[ind][target] = 1 if not_taken or taken else 0
        return dp[ind][target] == 1

    # Function to check if the array can be
    # partitioned into two equal subsets
    def equalPartition(self, n, arr):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        # If the total sum is odd, it cannot be
        # partitioned into two equal subsets
        if tot_sum % 2 == 1:
            return False
        else:
            k = tot_sum // 2

            # Initialize a DP table with dimensions
            # n x k+1 and initialize with -1
            dp = [[-1] * (k + 1) for _ in range(n)]

            # Return the result
            return self.func(n - 1, k, arr, dp)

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

    Related: Subset sum equals to target.
    """

    # Function to check if it's possible to partition
    # the array into two subsets with equal sum
    def func(self, ind, target, n, arr):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        # If the total sum is odd, it cannot
        # be partitioned into two equal subsets
        if tot_sum % 2 == 1:
            return False
        else:
            k = tot_sum // 2

            # Create a DP table with dimensions
            # n x k+1, initialized with False
            dp = [[False] * (k + 1) for _ in range(n)]

            # Base case: If the target sum is 0, it can
            # be achieved by not selecting any elements
            for i in range(n):
                dp[i][0] = True

            # Initialize the first row based
            # on the first element of the array
            if arr[0] <= k:
                dp[0][arr[0]] = True

            # Fill in the DP table using bottom-up approach
            for i in range(1, n):
                for target_val in range(1, k + 1):
                    # Exclude the current element
                    not_taken = dp[i - 1][target_val]

                    # Include the current element
                    # if it doesn't exceed the target
                    taken = False
                    if arr[i] <= target_val:
                        taken = dp[i - 1][target_val - arr[i]]

                    # Update the DP table
                    dp[i][target_val] = not_taken or taken

            # The final result is in the
            # last cell of the DP table
            return dp[n - 1][k]

    # Function to check if the array can
    # be partitioned into two equal subsets
    def equalPartition(self, n, arr):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        # If the total sum is odd, it cannot
        # be partitioned into two equal subsets
        if tot_sum % 2 == 1:
            return False
        else:
            k = tot_sum // 2

            # Return the result
            return self.func(n - 1, k, n, arr)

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

    Related: Subset sum equals to target.
    """

    # Function to check if it's possible to partition
    # the array into two subsets with equal sum
    def func(self, n, arr):
        tot_sum = 0

        # Calculate the total sum of the array
        for i in range(n):
            tot_sum += arr[i]

        # If the total sum is odd, it cannot
        # be partitioned into two equal subsets
        if tot_sum % 2 == 1:
            return False
        else:
            k = tot_sum // 2

            # Initialize a vector to represent the
            # previous row of the DP table
            prev = [False] * (k + 1)
            prev[0] = True

            # Initialize the first row based
            # on the first element of the array
            if arr[0] <= k:
                prev[arr[0]] = True

            # Fill in the DP table using a bottom-up approach
            for ind in range(1, n):
                # Initialize a vector to represent
                # the current row of the DP table
                cur = [False] * (k + 1)
                cur[0] = True

                for target in range(1, k + 1):
                    # Exclude the current element
                    not_taken = prev[target]

                    # Include the current element
                    # if it doesn't exceed the target
                    taken = False
                    if arr[ind] <= target:
                        taken = prev[target - arr[ind]]

                    # Update the current row of the DP table
                    cur[target] = not_taken or taken

                # Set the current row as the
                # previous row for the next iteration
                prev = cur

            # The final result is in the last cell
            # of the previous row of the DP table
            return prev[k]

    # Function to check if the array can
    # be partitioned into two equal subsets
    def equalPartition(self, n, arr):
        # Return the result
        return self.func(n, arr)

# TC: O(N*target).
# SC: O(target).
