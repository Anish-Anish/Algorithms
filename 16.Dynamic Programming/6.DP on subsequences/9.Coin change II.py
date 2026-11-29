"""
Coin change II

Give an array coins of n integers representing coin denominations. Your task is
to find the number of distinct combinations that sum up to a specified amount of
money. If it's impossible to achieve the exact amount with any combination of
coins, return 0.

Single coin can be used any number of times.

Return your answer with modulo 10^9+7.

Example 1:
    Input: coins = [2, 4,10], amount = 10
    Output: 4
    Explanation: The four combinations are:
        10 = 10
        10 = 4 + 4 + 2
        10 = 4 + 2 + 2 + 2
        10 = 2 + 2 + 2 + 2 + 2

Example 2:
    Input: coins = [5], amount = 5
    Output: 1
    Explanation: There is one combination: 5 = 5.

Constraints:
    1 <= n, coins[i], amount <= 10^3
    All the values of coins are unique.

Worked example:
    1. With [1, 2] and amount 4, use four 1s, a 2 and two 1s, or two 2s.
    2. There are three combinations.

Source:
https://takeuforward.org/practice/dsa/coin-change-ii
"""

amount = 4

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Target sum.
    """

    def __init__(self):
        self.MOD = int(1e9) + 7

    # Function to count the number of ways
    # to make change for a given target sum
    def func(self, arr, ind, T):
        # Base case: if we're at the first element
        if ind == 0:
            # Check if the target sum is
            # divisible by the first element
            return 1 if T % arr[0] == 0 else 0

        # Calculate the number of ways
        # without taking the current element
        notTaken = self.func(arr, ind - 1, T)

        # Calculate the number of ways
        # by taking the current element
        taken = 0
        if arr[ind] <= T:
            taken = self.func(arr, ind, T - arr[ind])

        # Return the sum of ways
        return (notTaken + taken) % self.MOD

    # Function to count the number of
    # ways to make change for the target sum
    def count(self, coins, N, amount):
        # Call the utility function to calculate the answer
        return self.func(coins, N - 1, amount)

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

    Related: Target sum.
    """

    def __init__(self):
        self.MOD = int(1e9) + 7

    # Function to count the number of ways
    # to make change for a given target sum
    def func(self, arr, ind, T, dp):
        # Base case: if we're at the first element
        if ind == 0:
            # Check if the target sum is
            # divisible by the first element
            return 1 if T % arr[0] == 0 else 0

        # If the result for this index and target
        # sum is already calculated, return it
        if dp[ind][T] != -1:
            return dp[ind][T]

        # Calculate the number of ways
        # without taking the current element
        notTaken = self.func(arr, ind - 1, T, dp)

        # Calculate the number of ways
        # by taking the current element
        taken = 0
        if arr[ind] <= T:
            taken = self.func(arr, ind, T - arr[ind], dp)

        # Store the sum of ways in
        # the DP table and return it
        dp[ind][T] = (notTaken + taken) % self.MOD
        return dp[ind][T]

    # Function to count the number of
    # ways to make change for the target sum
    def count(self, coins, N, amount):
        dp = [[-1 for _ in range(amount + 1)] for _ in range(N)]

        # Call the utility function to calculate the answer
        return self.func(coins, N - 1, amount, dp)

# TC: O(N*Target).
# SC: O(N*Target).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Target sum.
    """

    def __init__(self):
        self.MOD = int(1e9) + 7

    # Function to count the number of
    # ways to make change for the target sum
    def count(self, coins, N, amount):

        dp = [[0 for _ in range(amount + 1)] for _ in range(N)]

        # Initializing base condition
        for i in range(amount + 1):
            if i % coins[0] == 0:
                dp[0][i] = 1
            # Else condition is automatically fulfilled,
            # as dp array is initialized to zero

        for ind in range(1, N):
            for target in range(amount + 1):
                notTaken = dp[ind - 1][target]

                taken = 0
                if coins[ind] <= target:
                    taken = dp[ind][target - coins[ind]]

                dp[ind][target] = (notTaken + taken) % self.MOD

        # Return the result
        return dp[N - 1][amount]

# TC: O(N*Target).
# SC: O(N*Target).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Target sum.
    """

    def __init__(self):
        self.MOD = int(1e9) + 7

    # Function to count the number of
    # ways to make change for the target sum
    def count(self, coins, N, amount):
        # Initialize a list to store previous DP state
        prev = [0] * (amount + 1)

        # Initialize base condition
        for i in range(amount + 1):
            # There is one way to make change
            # for multiples of the first coin
            if i % coins[0] == 0:
                prev[i] = 1
            # Else condition is automatically fulfilled,
            # as the prev list is initialized to zero

        for ind in range(1, N):
            # Initialize a list to store current DP state
            cur = [0] * (amount + 1)
            for target in range(amount + 1):

                # Number of ways without taking current coin
                notTaken = prev[target]

                taken = 0
                if coins[ind] <= target:
                    # Number of ways by taking current coin
                    taken = cur[target - coins[ind]]

                # Total number of ways for current target
                cur[target] = (notTaken + taken) % self.MOD

            # Update the previous DP state with
            # the current state for the next coin
            prev = cur

        # Return the total number of ways
        # to make change for the target
        return prev[amount]

# TC: O(N*Target).
# SC: O(Target).
