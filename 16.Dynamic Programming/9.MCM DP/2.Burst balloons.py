"""
Burst balloons

Given n balloons, indexed from 0 to n - 1, each balloon is painted with a number
on it represented by an array nums. Burst all the balloons.

If the ith balloon is burst, the coins obtained are nums[i - 1] * nums[i] *
nums[i + 1]. If i - 1 or i + 1 goes out of bounds of the array, treat it as if
there is a balloon with a 1 painted on it.

Return the maximum coins that can be collected by bursting the balloons wisely.

Example 1:
    Input: nums = [3, 1, 5, 8]
    Output: 167
    Explanation:
        nums = [3, 1, 5, 8] --> [3, 5, 8] --> [3, 8] --> [8] --> []
        coins = 3*1*5 + 3*5*8 + 1*3*8 + 1*8*1 = 167.

Example 2:
    Input: nums = [1, 2, 3, 4]
    Output: 40
    Explanation:
        nums = [1, 2, 3, 4] --> [1, 2, 4] --> [1, 4] --> [4] --> []
        coins = 2*3*4 + 1*2*4 + 1*1*4 + 1*4*1 = 40.

Constraints:
    1 <= n <= 300
    1 <= nums[i] <= 100

Worked example:
    1. For [3, 1, 5] with boundary ones, burst 1 for 15 coins.
    2. Then burst 3 for 15 and 5 for 5. The total is 35.

Source:
https://takeuforward.org/practice/dsa/burst-balloons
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

    Related: Matrix chain multiplication.
    """

    # Recursive function to calculate
    # the maximum coins obtained
    def func(self, i, j, nums):
        if i > j:
            return 0
        maxCoins = float('-inf')

        # Iterate through each balloon to burst last
        for k in range(i, j + 1):
            # Calculate the coins obtained
            # by bursting the k-th balloon last
            coins = nums[i - 1] * nums[k] * nums[j + 1]

            # Recursively calculate the maximum
            # coins for the remaining balloons
            remainingCoins = (
                self.func(i, k - 1, nums) + self.func(k + 1, j, nums)
            )

            # Update the maximum coins
            maxCoins = max(maxCoins, coins + remainingCoins)

        # Return the result
        return maxCoins

    # Function to calculate the maximum coins obtained
    def maxCoins(self, nums):
        n = len(nums)

        # Add 1 to the beginning and end of nums array
        nums = [1] + nums + [1]

        # Call the helper function to compute maximum coins
        return self.func(1, n, nums)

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

    Related: Matrix chain multiplication.
    """

    # Recursive function to calculate
    # the maximum coins obtained
    def func(self, i, j, nums, dp):
        if i > j:
            return 0

        # Check if the subproblem is already solved
        if dp[i][j] != -1:
            return dp[i][j]

        maxCoins = float('-inf')

        # Iterate through each balloon to burst last
        for k in range(i, j + 1):
            # Calculate the coins obtained by
            # bursting the k-th balloon last
            coins = nums[i - 1] * nums[k] * nums[j + 1]

            # Recursively calculate the maximum
            # coins for the remaining balloons
            remainingCoins = (
                self.func(i, k - 1, nums, dp) + self.func(k + 1, j, nums, dp)
            )

            # Update the maximum coins
            maxCoins = max(maxCoins, coins + remainingCoins)

        # Return the result
        dp[i][j] = maxCoins
        return maxCoins

    # Function to calculate the maximum coins obtained
    def maxCoins(self, nums):
        n = len(nums)

        # Add 1 to the beginning and end of nums array
        nums = [1] + nums + [1]

        # Create a DP array for memoization
        dp = [[-1] * (n + 2) for _ in range(n + 2)]

        # Call the helper function to compute maximum coins
        return self.func(1, n, nums, dp)

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class Solution:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Matrix chain multiplication.
    """

    # Function to calculate the maximum coins obtained
    def maxCoins(self, nums):
        n = len(nums)

        # Add 1 to the beginning and end of nums array
        nums = [1] + nums + [1]

        # Create a DP array for memoization
        dp = [[0] * (n + 2) for _ in range(n + 2)]

        for i in range(n, 0, -1):
            for j in range(1, n + 1):
                if i > j:
                    continue
                maxi = float('-inf')

                # Iterate through each possible
                # balloon to burst last
                for ind in range(i, j + 1):
                    # Calculate the coins obtained by
                    # bursting the ind-th balloon last
                    coins = nums[i - 1] * nums[ind] * nums[j + 1]

                    # Calculate the maximum coins for the remaining balloons
                    remainingCoins = dp[i][ind - 1] + dp[ind + 1][j]

                    # Update the maximum coins
                    maxi = max(maxi, coins + remainingCoins)

                # Store the maximum value in dp table
                dp[i][j] = maxi

        # Return the result
        return dp[1][n]
