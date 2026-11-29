"""
Minimum coins

Given an integer array of coins representing coins of different denominations
and an integer amount representing a total amount of money. Return the fewest
number of coins that are needed to make up that amount. If that amount of money
cannot be made up by any combination of the coins, return -1. There are infinite
numbers of coins of each type

Example 1:
    Input: coins = [1, 2, 5], amount = 11
    Output: 3
    Explanation: 11 = 5 + 5 + 1. We need 3 coins to make up the amount 11.

Example 2:
    Input: coins = [2, 5], amount = 3
    Output: -1
    Explanation: It's not possible to make amount 3 with coins 2 and 5. Since we
        can't combine the coin 2 and 5 to make the amount 3, the output is -1.

Constraints:
    n=number of distinct denominations
    1 <= n <= 100
    1 <= coins[i], amount <= 10^3

Worked example:
    1. With coins [1, 3, 4] and amount 6, using 4 would require two more coins.
    2. Two copies of 3 reach 6 with the minimum count 2.

Source:
https://takeuforward.org/practice/dsa/minimum-coins
"""

amount = 7

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: 0 and 1 Knapsack.
    """

    mod = int(1e9) + 7

    # Function to calculate the minimum number
    # of elements to form the target sum
    def func(self, arr, ind, T):
        # Base case: If we're at the first element
        if ind == 0:
            # Check if the target sum is
            # divisible by the first element
            if T % arr[0] == 0:
                return T // arr[0]
            else:
                # Otherwise, return a very large
                # value to indicate it's not possible
                return int(1e9)

        # Calculate the minimum elements needed
        # without taking the current element
        not_taken = self.func(arr, ind - 1, T)

        # Calculate the minimum elements
        # needed by taking the current element
        taken = int(1e9)
        if arr[ind] <= T:
            taken = 1 + self.func(arr, ind, T - arr[ind])

        # Return minimum of 'notTaken' and 'taken'
        return min(not_taken, taken)

    # Function to find the minimum number
    # of coins needed to form the target sum
    def minimumCoins(self, coins, amount):
        n = len(coins)

        # Call utility function to calculate the answer
        ans = self.func(coins, n - 1, amount)

        # If 'ans' is still very large, it means
        # it's not possible to form the target sum
        if ans >= int(1e9):
            return -1

        # Return the minimum number of coins
        return ans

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

    Related: 0 and 1 Knapsack.
    """

    mod = int(1e9) + 7

    # Function to calculate the minimum number
    # of elements to form the target sum
    def func(self, arr, ind, T, dp):
        # Base case: If we're at the first element
        if ind == 0:
            # Check if the target sum is
            # divisible by the first element
            if T % arr[0] == 0:
                return T // arr[0]
            else:
                # Otherwise, return a very large
                # value to indicate it's not possible
                return int(1e9)

        # If the result for this index and target
        # sum is already calculated, return it
        if dp[ind][T] != -1:
            return dp[ind][T]

        # Calculate the minimum elements needed
        # without taking the current element
        not_taken = self.func(arr, ind - 1, T, dp)

        # Calculate the minimum elements
        # needed by taking the current element
        taken = int(1e9)
        if arr[ind] <= T:
            taken = 1 + self.func(arr, ind, T - arr[ind], dp)

        # Store the minimum of 'not_taken' and
        # 'taken' in the DP array and return it
        dp[ind][T] = min(not_taken, taken)
        return dp[ind][T]

    # Function to find the minimum number
    # of coins needed to form the target sum
    def minimumCoins(self, coins, amount):
        n = len(coins)

        # Create a DP (Dynamic Programming) table with n
        # rows and amount+1 columns and initialize it with -1
        dp = [[-1] * (amount + 1) for _ in range(n)]

        # Call utility function to calculate the answer
        ans = self.func(coins, n - 1, amount, dp)

        # If 'ans' is still very large, it means
        # it's not possible to form the target sum
        if ans >= int(1e9):
            return -1

        # Return the minimum number of coins
        return ans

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

    Related: 0 and 1 Knapsack.
    """

    # Function to find the minimum number
    # of elements needed to form the target sum
    def minimumCoins(self, coins, amount):
        n = len(coins)

        # Create a 2D DP table with
        # n rows and amount+1 columns
        dp = [[0] * (amount + 1) for _ in range(n)]

        # Initialize the first row of the DP table
        for i in range(amount + 1):
            if i % coins[0] == 0:
                dp[0][i] = i // coins[0]
            else:
                dp[0][i] = int(1e9)

        # Fill the DP table using a bottom-up approach
        for ind in range(1, n):
            for target in range(amount + 1):
                # Calculate the minimum elements needed
                # without taking the current element
                notTake = dp[ind - 1][target]

                # Calculate the minimum elements
                # needed by taking the current element
                take = int(1e9)
                if coins[ind] <= target:
                    take = 1 + dp[ind][target - coins[ind]]

                # Store the minimum of 'notTake'
                # and 'take' in the DP table
                dp[ind][target] = min(notTake, take)

        # The answer is in the bottom-right cell
        ans = dp[n - 1][amount]

        # If 'ans' is still very large, it means
        # it's not possible to form the target sum
        if ans >= int(1e9):
            return -1

        # Return the minimum number of coins needed
        return ans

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

    Related: 0 and 1 Knapsack.
    """

    # Function to find the minimum number
    # of elements needed to form the target sum
    def minimumCoins(self, coins, amount):
        n = len(coins)

        # Initialize two lists to store
        # the previous and current DP states
        prev = [0] * (amount + 1)
        cur = [0] * (amount + 1)

        # Initialize the first row of the DP table
        for i in range(amount + 1):
            if i % coins[0] == 0:
                prev[i] = i // coins[0]
            # Set it to a very large value if not possible
            else:
                prev[i] = int(1e9)

        # Fill the DP table using a bottom-up approach
        for ind in range(1, n):
            for target in range(amount + 1):
                # Calculate the minimum elements needed
                # without taking the current element
                notTake = prev[target]

                # Calculate the minimum elements
                # needed by taking the current element
                take = int(1e9)
                if coins[ind] <= target:
                    take = 1 + cur[target - coins[ind]]

                # Store the minimum of 'notTake'
                # and 'take' in the current DP state
                cur[target] = min(notTake, take)

            # Update the previous DP state with
            # the current state for the next iteration
            prev[:] = cur

        # The answer is in the last row of the DP table
        ans = prev[amount]

        # If 'ans' is still very large, it means
        # it's not possible to form the target sum
        if ans >= int(1e9):
            return -1

        # Return the minimum number of coins
        return ans

# TC: O(N*Target).
# SC: O(Target).
