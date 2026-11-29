"""
Rod cutting problem

Given a rod of length N inches and an array price[] where price[i] denotes the
value of a piece of rod of length i inches (1-based indexing). Determine the
maximum value obtainable by cutting up the rod and selling the pieces. Make any
number of cuts, or none at all, and sell the resulting pieces.

Example 1:
    Input: price = [1, 6, 8, 9, 10, 19, 7, 20], N = 8
    Output: 25
    Explanation: Cut the rod into lengths of 2 and 6 for a total price of 6 +
        19= 25.

Example 2:
    Input: price = [1, 5, 8, 9], N = 4
    Output: 10
    Explanation: Cut the rod into lengths of 2 and 2 for a total price of 5 + 5
        = 10.

Constraints:
    1 <= N <= 1000
    1 <= price[i] <= 10^5

Worked example:
    1. For length 4 with prices [1, 5, 6, 7], two pieces of length 2 sell for
       10.
    2. That is more than selling the whole rod for 7.

Source:
https://takeuforward.org/practice/dsa/rod-cutting-problem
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

    Related: Unbounded knapsack.
    """

    # Function to solve the rod
    # cutting problem using memoization
    def func(self, ind, n, price):
        # Base case: If there is only one rod
        # piece, its value is price[0] * n
        if ind == 0:
            return price[0] * n

        # Calculate the maximum value by
        # not taking the current rod piece
        not_taken = self.func(ind - 1, n, price)

        # Calculate the length of the rod
        # corresponding to the current index
        rod_length = ind + 1

        # Initialize the value for taking the
        # current rod piece as very small
        taken = float('-inf')

        # If the rod length is less than or equal
        # to the remaining length, consider taking it
        if rod_length <= n:
            taken = price[ind] + self.func(ind, n - rod_length, price)

        # Return the maximum value
        return max(not_taken, taken)

    # Function to initialize the DP table
    # and start the rod cutting process
    def rod_cutting(self, price, n):

        # Call the utility function to
        # calculate the maximum value
        return self.func(n - 1, n, price)

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Unbounded knapsack.
    """

    # Function to solve the rod
    # cutting problem using memoization
    def func(self, ind, n, price, dp):
        # Base case: If there is only one rod
        # piece, its value is price[0] * n
        if ind == 0:
            return price[0] * n

        # If the result for this state is
        # already calculated, return it
        if dp[ind][n] != -1:
            return dp[ind][n]

        # Calculate the maximum value by
        # not taking the current rod piece
        not_taken = self.func(ind - 1, n, price, dp)

        # Calculate the length of the rod
        # corresponding to the current index
        rod_length = ind + 1

        # Initialize the value for taking the
        # current rod piece as very small
        taken = float('-inf')

        # If the rod length is less than or equal
        # to the remaining length, consider taking it
        if rod_length <= n:
            taken = price[ind] + self.func(ind, n - rod_length, price, dp)

        # Store the maximum value in
        # the DP table and return it
        dp[ind][n] = max(not_taken, taken)
        return dp[ind][n]

    # Function to initialize the DP table
    # and start the rod cutting process
    def rod_cutting(self, price, n):
        # Initialize DP table with
        # -1 (indicating uncalculated states)
        dp = [[-1] * (n + 1) for _ in range(n)]

        # Call the utility function to
        # calculate the maximum value
        return self.func(n - 1, n, price, dp)

# TC: O(N*Rod length).
# SC: O(N*rod length).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Unbounded knapsack.
    """

    # Function to solve the rod
    # cutting problem using memoization
    def func(self, ind, n, price, dp):
        # Base case: If there is only one rod
        # piece, its value is price[0] * n
        if ind == 0:
            return price[0] * n

        # If the result for this state is
        # already calculated, return it
        if dp[ind][n] != -1:
            return dp[ind][n]

        # Calculate the maximum value by
        # not taking the current rod piece
        not_taken = self.func(ind - 1, n, price, dp)

        # Calculate the length of the rod
        # corresponding to the current index
        rod_length = ind + 1

        # Initialize the value for taking the
        # current rod piece as very small
        taken = float('-inf')

        # If the rod length is less than or equal
        # to the remaining length, consider taking it
        if rod_length <= n:
            taken = price[ind] + self.func(ind, n - rod_length, price, dp)

        # Store the maximum value in
        # the DP table and return it
        dp[ind][n] = max(not_taken, taken)
        return dp[ind][n]

    # Function to initialize the DP table
    # and start the rod cutting process
    def rod_cutting(self, price, n):
        # Initialize DP table with
        # -1 (indicating uncalculated states)
        dp = [[-1] * (n + 1) for _ in range(n)]

        # Call the utility function to
        # calculate the maximum value
        return self.func(n - 1, n, price, dp)

# TC: O(N*Rod length).
# SC: O(N*rod length).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Unbounded knapsack.
    """

    # Function to solve the rod cutting problem
    def rodCutting(self, price, n):
        # Initialize DP table with dimensions [n + 1]
        prev = [0] * (n + 1)
        cur = [0] * (n + 1)

        for length in range(n + 1):
            prev[length] = price[0] * length

        # Fill the DP table
        for ind in range(1, n):
            for length in range(1, n + 1):

                # Case when the piece is not taken
                notTaken = prev[length]

                # Case when the piece is taken
                taken = float('-inf')

                # Length of the rod piece
                # corresponding to the current index
                rodLength = ind + 1

                # Check if the piece can be taken
                if rodLength <= length:
                    taken = price[ind] + cur[length - rodLength]

                # Update cur[length] with the maximum of
                # including or not including the current piece
                cur[length] = max(notTaken, taken)

            # Copy cur to prev
            prev = cur[:]

        # Return the result
        return prev[n]

# SC: O(rod length).
