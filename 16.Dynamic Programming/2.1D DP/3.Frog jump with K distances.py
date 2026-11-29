"""
Frog jump with K distances

A frog wants to climb a staircase with n steps. Given an integer array heights,
where heights[i] contains the height of the i-th step, and an integer k.

To jump from the i-th step to the j-th step, the frog requires abs(heights[i] -
heights[j]) energy, where abs() denotes the absolute difference. The frog can
jump from the i-th step to any step in the range [i + 1, i + k], provided it
exists.

Return the minimum amount of energy required by the frog to go from the 0^th
step to the (n-1)^th step.

Example 1:
    Input: heights = [10, 5, 20, 0, 15], k = 2
    Output: 15
    Explanation:
        0th step -> 2nd step, cost = abs(10 - 20) = 10
        2nd step -> 4th step, cost = abs(20 - 15) = 5
        Total cost = 10 + 5 = 15.

Example 2:
    Input: heights = [15, 4, 1, 14, 15], k = 3
    Output: 2
    Explanation:
        0th step -> 3rd step, cost = abs(15 - 14) = 1
        3rd step -> 4th step, cost = abs(14 - 15) = 1
        Total cost = 1 + 1 = 2.

Constraints:
    1 <= n <= 10^4
    1 <= k <= 10
    0 <= heights[i] <= 10^4

Worked example:
    1. For [10, 30, 40, 15] and k = 3, jump from the first stone to the last.
    2. Its cost is 5, which equals the net height change and is minimal.

Source:
https://takeuforward.org/practice/dsa/frog-jump-with-k-distances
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

    #Helper function for recursion
    def func(self, ind, heights, k):
        #Base case
        if ind == 0:
            return 0

        #Initialize mmStep to INT_MAX
        mmStep = float('inf')

        #Try all possible steps
        for j in range(1, k + 1):

            #Check if ind-j is non negative
            if ind - j >= 0:
                jump = (
                    self.func(ind - j, heights, k) + abs(heights[ind] -
                    heights[ind - j])
                )

                #Update the mimimum energy
                mmStep = min(mmStep, jump)

        #Return the answer
        return mmStep

    # Function to find the mimimum
    # energy to reach last stair
    def frogJump(self, heights, k):
        ind = len(heights) - 1

        #Return the mimimum energy
        return self.func(ind, heights, k)

# TC: O(k^N).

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

    #Function for recusion using memoization
    def func(self, ind, heights, k, dp):
        # Base case
        if ind == 0:
            return 0

        # If the result for this index has been
        # previously calculated, return it
        if dp[ind] != -1:
            return dp[ind]

        # Initialize mmStep to float('inf')
        mmStep = float('inf')

        # Try all possible jumps
        for j in range(1, k + 1):
            # Check if ind - j is non-negative
            if ind - j >= 0:
                jump = (
                    self.func(ind - j, heights, k, dp) + abs(heights[ind] -
                    heights[ind - j])
                )

                #Update the minimum energy
                mmStep = min(mmStep, jump)

        # Store the result in dp array and return
        dp[ind] = mmStep
        return dp[ind]

    def frogJump(self, heights, k):
        ind = len(heights) - 1

        # Initialize a memoization array
        # to store calculated results
        dp = [-1] * (ind + 1)

        # Return the minimum energy
        return self.func(ind, heights, k, dp)

# TC: O(k*N).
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

    def frogJump(self, heights, k):
        ind = len(heights)

        # Initialize a memoization array
        # to store calculated results
        dp = [-1] * (ind + 1)
        dp[0] = 0

        # Loop through the array
        for i in range(1, ind):
            mmSteps = float('inf')

            # Loop to try all possible jumps from 1 to k
            for j in range(1, k + 1):
                if i - j >= 0:
                    jump = dp[i - j] + abs(heights[i] - heights[i - j])

                    #Update the minimum energy
                    mmSteps = min(jump, mmSteps)

            dp[i] = mmSteps

        # Result is stored in the last element of dp
        return dp[ind - 1]

# TC: O(N*k).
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

    # Function to find the mimimum
    # energy to reach last stair
    def frogJump(self, heights, k):
        n = len(heights)

        # Use a rolling vector of size k
        # to store only last k dp values
        dp = [0] * k  # dp[i % k] stores the energy to reach stair i

        # Start filling the dp values from 1 to n-1
        for i in range(1, n):
            mmSteps = float('inf')

            # Loop to try all possible jumps from '1' to 'k'
            for j in range(1, k + 1):
                if i - j >= 0:
                    prevIndex = (i - j) % k
                    jump = dp[prevIndex] + abs(heights[i] - heights[i - j])

                    # Update the Minimum energy
                    mmSteps = min(mmSteps, jump)

            # Store the current result in rolling vector
            dp[i % k] = mmSteps

        # Result is stored in the last index
        return dp[(n - 1) % k]
