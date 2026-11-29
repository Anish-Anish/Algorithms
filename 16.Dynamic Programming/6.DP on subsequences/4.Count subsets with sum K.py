"""
Count subsets with sum K

Given an array arr of n integers and an integer K, count the number of subsets
of the given array that have a sum equal to K. Return the result modulo (10^9 +
7).

Example 1:
    Input: arr = [2, 3, 5, 16, 8, 10], K = 10
    Output: 3
    Explanation: The subsets are [2, 8], [10], and [2, 3, 5].

Example 2:
    Input: arr = [1, 2, 3, 4, 5], K = 5
    Output: 3
    Explanation: The subsets are [5], [2, 3], and [1, 4].

Constraints:
    1 <= n <= 100
    1 <= arr[i] <= 10^3
    1 <= K <= 10^3

Worked example:
    1. For [1, 1, 2] and k = 2, take both 1s or take 2 alone.
    2. There are two subsets that reach the target.

Source:
https://takeuforward.org/practice/dsa/count-subsets-with-sum-k
"""

MODULO = 10**9 + 7

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Partition a set into two subsets with minimum absolute sum
    difference.
    """

    # Function to count the number of
    # subsets with sum k using recursion
    def findWaysUtil(self, ind, target, arr):
        # Base case: If the target sum
        # is 0, we found a valid subset
        if target == 0:
            return 1

        # Base case: If we have considered all elements
        # and the target is still not 0, return 0
        if ind == 0:
            return 1 if arr[0] == target else 0

        # Exclude the current element
        notTaken = self.findWaysUtil(ind - 1, target, arr)

        # Include the current element if
        # it doesn't exceed the target
        taken = 0
        if arr[ind] <= target:
            taken = self.findWaysUtil(ind - 1, target - arr[ind], arr)

        # Return the result. Also, take
        # modulo for the code to be accepted
        return (notTaken + taken) % MODULO

    # Function to find out number of subsets with sum k
    def perfectSum(self, arr, K):
        n = len(arr)

        # Return the result
        return self.findWaysUtil(n - 1, K, arr)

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

    Related: Partition a set into two subsets with minimum absolute sum
    difference.
    """

    # Function to count the number of
    # subsets with sum k using memoization
    def findWaysUtil(self, ind, target, arr, dp):
        # Base case: If the target sum
        # is 0, we found a valid subset
        if target == 0:
            return 1

        # Base case: If we have considered all elements
        # and the target is still not 0, return 0
        if ind == 0:
            return 1 if arr[0] == target else 0

        # If the result for this state
        # is already calculated, return it
        if dp[ind][target] != -1:
            return dp[ind][target]

        # Exclude the current element
        notTaken = self.findWaysUtil(ind - 1, target, arr, dp)

        # Include the current element if
        # it doesn't exceed the target
        taken = 0
        if arr[ind] <= target:
            taken = self.findWaysUtil(ind - 1, target - arr[ind], arr, dp)

        # Store the result in DP table and return
        # Also, take modulo for the code to be accepted
        dp[ind][target] = (notTaken + taken) % MODULO
        return dp[ind][target]

    # Function to find out number of subsets with sum k
    def perfectSum(self, arr, K):
        n = len(arr)

        # DP array to store the subproblems
        dp = [[-1] * (K + 1) for _ in range(n)]

        # Return the result
        return self.findWaysUtil(n - 1, K, arr, dp)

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

    Related: Partition a set into two subsets with minimum absolute sum
    difference.
    """

    # Function to find out number of subsets with sum k
    def perfectSum(self, arr, K):
        n = len(arr)

        # Create a 2D DP table with dimensions
        # n x k+1, initialized with zeros
        dp = [[0] * (K + 1) for _ in range(n)]

        # Base case: If the target sum is 0, there
        # is one valid subset (the empty subset)
        for i in range(n):
            dp[i][0] = 1

        # Initialize the first row based
        # on the first element of the array
        if arr[0] <= K:
            dp[0][arr[0]] = 1

        # Fill in the DP table using a bottom-up approach
        for ind in range(1, n):
            for target in range(1, K + 1):
                # Exclude the current element
                notTaken = dp[ind - 1][target]

                # Include the current element if
                # it doesn't exceed the target
                taken = 0
                if arr[ind] <= target:
                    taken = dp[ind - 1][target - arr[ind]] % MODULO

                # Update the DP table and take
                # modulo for the code to be accepted
                dp[ind][target] = (notTaken + taken) % MODULO

        # The final result is in the last cell of table
        return dp[n - 1][K]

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

    Related: Partition a set into two subsets with minimum absolute sum
    difference.
    """

    # Function to find out number of subsets with sum k
    def perfectSum(self, arr, K):
        n = len(arr)

        # Initialize a vector 'prev' to represent
        # the previous row of the DP table
        prev = [0] * (K + 1)

        # Base case: If the target sum is 0,
        # there is one valid subset (the empty subset)
        prev[0] = 1

        # Initialize the first row based
        # on the first element of the array
        if arr[0] <= K:
            prev[arr[0]] = 1

        # Fill in the DP table
        # using a bottom-up approach
        for ind in range(1, n):
            # Create a vector 'cur' to represent
            # the current row of the DP table
            cur = [0] * (K + 1)

            cur[0] = 1

            for target in range(1, K + 1):
                # Exclude the current element
                notTaken = prev[target]

                # Include the current element
                # if it doesn't exceed the target
                taken = 0
                if arr[ind] <= target:
                    taken = prev[target - arr[ind]]

                # Update the current row of the DP table
                cur[target] = (notTaken + taken) % MODULO

            # Set 'cur' as 'prev' for the next iteration
            prev = cur

        # The final result is in the
        # last cell of the 'prev' vector
        return prev[K]

# TC: O(N*target).
# SC: O(target).
