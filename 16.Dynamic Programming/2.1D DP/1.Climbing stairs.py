"""
Climbing stairs

Given an integer n, there is a staircase with n steps, starting from the 0^th
step.

Determine the number of unique ways to reach the n^th step, given that each move
can be either 1 or 2 steps at a time.

Example 1:
    Input: n = 2
    Output: 2
    Explanation:
        There are 2 unique ways to climb to the 2nd step:
        1) 1 step + 1 step
        2) 2 steps

Example 2:
    Input: n = 3
    Output: 3
    Explanation:
        There are 3 unique ways to climb to the 3rd step:
        1) 1 step + 1 step + 1 step
        2) 2 steps + 1 step
        3) 1 step + 2 steps

Constraints:
    1 <= n <= 45

Worked example:
    1. For four steps, the counts for steps 1, 2, and 3 are 1, 2, and 3.
    2. The count at step 4 is 3 + 2 = 5.

Source:
https://takeuforward.org/practice/dsa/climbing-stairs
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

    Related: Frog Jump.
    """

    # Function to count total ways to reach nth stair
    def climbStairs(self, n):
        # Base case
        if n == 0:
            return 1
        if n == 1:
            return 1

        # Taking 1 step at a time
        oneStep = self.climbStairs(n-1)

        # Taking 2 steps at a time
        twoSteps = self.climbStairs(n-2)

        # Return total ways
        return oneStep + twoSteps

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Frog Jump.
    """

    #Helper function to apply memoization
    def func(self, n, dp):
        # Base condition
        if n <= 1:
            return 1

        # Check if the subproblem is already solved
        if dp[n] != -1:
            return dp[n]

        # Return the calculated value
        dp[n] = self.func(n-1, dp) + self.func(n-2, dp)
        return dp[n]

    # Function to count total ways to reach nth stair
    def climbStairs(self, n):
        # Initialize dp array with -1
        dp = [-1] * (n + 1)

        return self.func(n, dp)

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

    Related: Frog Jump.
    """

    # Function to count total ways to reach nth stair
    def climbStairs(self, n):
        # Declare dp array of size n+1
        dp = [-1] * (n + 1)

        # Insert the values of base conditions
        dp[0] = 1
        dp[1] = 1

        # Iterate and update every index of dp array
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        # Return the answer
        return dp[n]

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

    Related: Frog Jump.
    """

    # Function to count total ways to reach nth stair
    def climbStairs(self, n):
        # Initialize two variables to
        # store previous results
        prev2 = 1;
        prev = 1;

        #Iterate and update the variables
        for i in range(2, n+1):
            cur_i = prev2 + prev;
            prev2 = prev;
            prev = cur_i;

        #Return the answer as prev
        return prev;

# TC: O(N).
# SC: O(1).
