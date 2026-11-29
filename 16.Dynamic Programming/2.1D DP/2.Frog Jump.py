"""
Frog Jump

A frog wants to climb a staircase with n steps. Given an integer array heights,
where heights[i] contains the height of the i-th step.

To jump from the i-th step to the j-th step, the frog requires abs(heights[i] -
heights[j]) energy, where abs() denotes the absolute difference. The frog can
jump from any step (i-th) either one (i+1) or two (i+2) steps, provided it
exists.

Return the minimum amount of energy required by the frog to go from the 0^th
step to the (n-1)^th step.

Example 1:
    Input: heights = [2, 1, 3, 5, 4]
    Output: 2
    Explanation:
        One possible route can be,
        0th step -> 2nd Step = abs(2 - 3) = 1
        2nd step -> 4th step = abs(3 - 4) = 1
        Total = 1 + 1 = 2.

Example 2:
    Input: heights = [7, 5, 1, 2, 6]
    Output: 9
    Explanation:
        One possible route can be,
        0th step -> 1st Step = abs(7 - 5) = 2
        1st step -> 3rd step = abs(5 - 2) = 3
        3rd step -> 4th step = abs(2 - 6) = 4
        Total = 2 + 3 + 4 = 9.

Constraints:
    1 <= n <= 10^4
    0 <= heights[i] <= 10^4

Worked example:
    1. For heights [10, 30, 20], jump directly from 10 to 20 for cost 10.
    2. Going through 30 costs 20 + 10 = 30, so use the direct jump.

Source:
https://takeuforward.org/practice/dsa/frog-jump
"""

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Define the problem in terms of indices. The array indexes [0, 1, 2, ...,
      n-1] represent the stairs. The function f(n-1) represents the minimum
      energy needed to jump from stair 0 to stair n-1. The base case is f(0) =
      0.
    - Explore all possible choices to reach the target stair. The frog can jump
      either one step or two steps. The cost of each jump is derived from the
      height array, and the remaining cost is obtained through recursive calls.

    Related: Climbing stairs.
    """

    # Helper function to compute the minimum energy required recursively
    def _frogJump(self, heights, ind):
        # Base case: if the frog is at the first step
        if ind == 0:
            return 0

        # Recursively calculate the energy required to jump to the current step
        # from the previous step
        jumpOne = (
            self._frogJump(heights, ind - 1) + abs(heights[ind] - heights[ind -
            1])
        )

        # Initialize jumpTwo to a large value
        jumpTwo = float('inf')

        # If possible, recursively calculate the energy required to jump to the
        # current step from two steps back
        if ind > 1:
            jumpTwo = (
                self._frogJump(heights, ind - 2) + abs(heights[ind] -
                heights[ind - 2])
            )

        # Return the minimum energy required to reach the current step
        return min(jumpOne, jumpTwo)

    # Main function to calculate the minimum energy required
    def frogJump(self, heights):
        n = len(heights)
        return self._frogJump(heights, n - 1)

# TC: O(2N).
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

    Related: Climbing stairs.
    """

    def solve(self, ind, heights, dp):
        if ind == 0:
            # Base case
            return 0
        if dp[ind] != -1:
            # Memoized result
            return dp[ind]

        jumpOne = (
            self.solve(ind - 1, heights, dp) + abs(heights[ind] - heights[ind -
            1])
        )
        jumpTwo = float('inf')
        if ind > 1:
            jumpTwo = (
                self.solve(ind - 2, heights, dp) + abs(heights[ind] -
                heights[ind - 2])
            )
        # Store and return result
        dp[ind] = min(jumpOne, jumpTwo)
        return dp[ind]

    def frogJump(self, heights):
        n = len(heights)
        dp = [-1] * n
        # Start solving from the last stair
        return self.solve(n - 1, heights, dp)

# TC: O(N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Step 1: Declare a dp array of size n, where n is the number of stairs.
    - Step 2: Initialize the base condition: dp[0] = 0, since no energy is
      required to stay on the first stair.
    - Step 3: Set up an iterative loop to traverse the array from index 1 to
      n-1.

    Related: Climbing stairs.
    """

    def frogJump(self, heights):
        n = len(heights)
        dp = [-1] * n
        dp[0] = 0 # Base case

        # Iterative calculation
        for ind in range(1, n):
            jumpOne = dp[ind - 1] + abs(heights[ind] - heights[ind - 1])
            jumpTwo = float('inf')
            if ind > 1:
                jumpTwo = dp[ind - 2] + abs(heights[ind] - heights[ind - 2])
            # Store minimum energy for this stair
            dp[ind] = min(jumpOne, jumpTwo)
        # Return the minimum energy required to reach the last stair
        return dp[n - 1]

# TC: O(N).
# SC: O(N).

# =====================================================
# Space Optimisation:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Prev: Represents the energy required to reach the previous stair.
    - Prev2: Represents the energy required to reach the stair before the
      previous one.
    - For each stair from the second to the last, compute the energy required
      based on the values of prev and prev2.

    Related: Climbing stairs.
    """

    def frogJump(self, heights):
        n = len(heights)
        prev = 0
        prev2 = 0 # Initialize for base cases

        # Iterative calculation
        for i in range(1, n):
            jumpOne = prev + abs(heights[i] - heights[i - 1])
            jumpTwo = float('inf')
            if i > 1:
                jumpTwo = prev2 + abs(heights[i] - heights[i - 2])

            # Minimum energy for current stair
            cur_i = min(jumpOne, jumpTwo)
            # Update previous values
            prev2 = prev
            prev = cur_i

        # Return the minimum energy required to reach the last stair
        return prev

# TC: O(N).
# SC: O(1).
