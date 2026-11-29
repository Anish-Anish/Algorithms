"""
House robber

A robber is targeting to rob houses from a street. Each house has security
measures that alert the police when two adjacent houses are robbed. The houses
are arranged in a circular manner, thus the first and last houses are adjacent
to each other.

Given an integer array money, where money[i] represents the amount of money that
can be looted from the (i+1)^th house. Return the maximum amount of money that
the robber can loot without alerting the police.

Example 1:
    Input: money = [2, 1, 4, 9]
    Output: 10
    Explanation:
        [2, 1, 4, 9] The underlined houses would give the maximum loot.
        Note that we cannot loot the 1st and 4th houses together.

Example 2:
    Input: money = [1, 5, 2, 1, 6]
    Output: 11
    Explanation:
        [1, 5, 2, 1, 6] The underlined houses would give the maximum loot.

Constraints:
    1 <= money.length <= 10^5
    0 <= money[i] <= 1000

Worked example:
    1. For circular houses [2, 3, 2], the two 2s are adjacent.
    2. Both linear ranges allow the middle house alone, giving 3.

Source:
https://takeuforward.org/practice/dsa/house-robber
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

    Related: Maximum sum of non adjacent elements.
    """

    #Function to solve the problem using recursion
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

    def houseRobber(self, money):
        n = len(money)
        arr1 = []
        arr2 = []

        # If array has only one element, return that
        if n == 1:
            return money[0]

        for i in range(n):
            # Store every element in
            # arr1 except the last element
            if i != n - 1:
                arr1.append(money[i])

            # Store every element in
            # arr2 except the first element
            if i != 0:
                arr2.append(money[i])

        ans1 = self.func(len(arr1) - 1, arr1)
        ans2 = self.func(len(arr2) - 1, arr2)

        # Return the maximum of ans1 and ans2
        return max(ans1, ans2)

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

    Related: Maximum sum of non adjacent elements.
    """

    #Function to solve the problem using memoization
    def func(self, ind, arr, dp):
        # Base cases
        if ind == 0:
            return arr[ind]
        if ind < 0:
            return 0

        # If dp[ind] already has a value, return it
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

    def houseRobber(self, money):
        n = len(money)
        if n == 0:
            return 0
        if n == 1:
            return money[0]

        # Exclude last element
        arr1 = money[:-1]

        # Exclude first element
        arr2 = money[1:]

        # Initialize the dp arrays with -1
        dp1 = [-1] * n
        ans1 = self.func(len(arr1) - 1, arr1, dp1)

        dp2 = [-1] * n
        ans2 = self.func(len(arr2) - 1, arr2, dp2)

        # Return the maximum of ans1 and ans2
        return max(ans1, ans2)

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

    Related: Maximum sum of non adjacent elements.
    """

    #Function to solve the problem using tabulation
    def func(self, nums):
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

    def houseRobber(self, money):
        n = len(money)
        if n == 0:
            return 0
        if n == 1:
            return money[0]

        # Exclude last element
        arr1 = money[:-1]

        # Exclude first element
        arr2 = money[1:]

        ans1 = self.func(arr1)
        ans2 = self.func(arr2)

        # Return the maximum of ans1 and ans2
        return max(ans1, ans2)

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

    Related: Maximum sum of non adjacent elements.
    """

    #Function to solve the problem using tabulation
    def func(self, nums):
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

    def houseRobber(self, money):
        n = len(money)
        if n == 0:
            return 0
        if n == 1:
            return money[0]

        # Exclude last element
        arr1 = money[:-1]

        # Exclude first element
        arr2 = money[1:]

        ans1 = self.func(arr1)
        ans2 = self.func(arr2)

        # Return the maximum of ans1 and ans2
        return max(ans1, ans2)

# TC: O(N).
# SC: O(N).
