"""
Minimum cost to cut the stick

Given a wooden stick of length n units. The stick is labelled from 0 to n. Given
an integer array cuts where cuts[i] denotes a position you should perform a cut
at. Perform the cuts in any order, you can change the order of the cuts as you
wish.

The cost of one cut is the length of the stick to be cut, the total cost is the
sum of costs of all cuts. When a stick is cut, it will be split into two smaller
sticks (i.e. the sum of their lengths is the length of the stick before the
cut). Return the minimum total cost of the cuts.

Example 1:
    Input: n = 7, cuts = [1, 3, 4, 5]
    Diagram:
        cuts = [1, 3, 4, 5]
    Output: 16
    Explanation: Using cuts order = [1, 3, 4, 5] as in the input leads to the
        following scenario:
        The first cut is done to a rod of length 7 so the cost is 7. The second
        cut is done to a rod of length 6 (i.e. the second part of the first
        cut), the third is done to a rod of length 4 and the last cut is to a
        rod of length 3. The total cost is 7 + 6 + 4 + 3 = 20.
        Rearranging the cuts to be [3, 5, 1, 4] for example will lead to a
        scenario with total cost = 16 (as shown in the example photo 7 + 4 + 3 +
        2 = 16).

Example 2:
    Input: n = 7, cuts = [1, 3, 6]
    Output: 14
    Explanation: The optimal order for cutting the stick is [3, 1, 6].
        The cost will be => 7 + 3 + 4 => 14.

Constraints:
    2 <= n <= 10^5
    1 <= cuts.length <= min(n-1, 100)
    1 <= cuts[i] <= n - 1
    All integers in cuts array are unique.

Worked example:
    1. For length 7 and cuts [1, 3, 4], cut at 3 first for cost 7.
    2. Cuts at 1 and 4 then cost 3 and 4. The minimum total is 14.

Source:
https://takeuforward.org/practice/dsa/minimum-cost-to-cut-the-stick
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

    Related: Partition Array for Maximum Sum.
    """

    # Function to calculate the minimum cost incurred
    def func(self, i, j, cuts):
        # Base case: If i is greater than
        # j, there are no cuts to consider.
        if i > j:
            return 0

        mini = float('inf')

        for ind in range(i, j + 1):
            # Calculate the cost for
            # making a cut at position 'ind'.
            ans = (
                cuts[j + 1] - cuts[i - 1] + self.func(i, ind - 1, cuts) +
                self.func(ind + 1, j, cuts)
            )

            mini = min(mini, ans)

        # Return the result
        return mini

    # Function to compute the minimum cost
    def minCost(self, n, cuts):
        c = len(cuts)
        # Modify the cuts array by adding 0
        # at the beginning and 'n' at the end.
        cuts = [0] + sorted(cuts) + [n]

        # Call the recursive function to find minimum cost.
        return self.func(1, c, cuts)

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

    Related: Partition Array for Maximum Sum.
    """

    # Function to calculate the minimum cost incurred
    def func(self, i, j, cuts, dp):
        # Base case: If i is greater than
        # j, there are no cuts to consider.
        if i > j:
            return 0

        # Check if the subproblem is already solved
        if dp[i][j] != -1:
            return dp[i][j]

        mini = float('inf')

        for ind in range(i, j + 1):
            # Calculate the cost for
            # making a cut at position 'ind'.
            ans = (
                cuts[j + 1] - cuts[i - 1] + self.func(i, ind - 1, cuts, dp) +
                self.func(ind + 1, j, cuts, dp)
            )

            mini = min(mini, ans)

        # Return the result
        dp[i][j] = mini
        return mini

    # Function to compute the minimum cost
    def minCost(self, n, cuts):
        c = len(cuts)
        # Modify the cuts array by adding 0
        # at the beginning and 'n' at the end.
        cuts = [0] + sorted(cuts) + [n]

        # Create a DP table to store calculated values.
        dp = [[-1] * (c + 2) for _ in range(c + 2)]

        # Call the recursive function to find minimum cost.
        return self.func(1, c, cuts, dp)

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class Solution:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Partition Array for Maximum Sum.
    """

    # Function to compute the minimum cost incurred
    def minCost(self, n, cuts):
        c = len(cuts)

        # Modify the cuts array by adding 0
        # at the beginning and 'n' at the end.
        cuts.append(n)
        cuts.append(0)
        cuts.sort()

        # Create a DP table to store calculated values.
        dp = [[0] * (c + 2) for _ in range(c + 2)]

        for i in range(c, 0, -1):
            for j in range(1, c + 1):
                if i > j:
                    continue

                mini = float('inf')

                for ind in range(i, j + 1):
                    # Calculate the cost for
                    # making a cut at position 'ind'.
                    ans = (
                        cuts[j + 1] - cuts[i - 1] + dp[i][ind - 1] + dp[ind +
                        1][j]
                    )

                    mini = min(mini, ans)

                # Store the minimum value in dp table
                dp[i][j] = mini

        # Return the result
        return dp[1][c]

# SC: O(C*C).
