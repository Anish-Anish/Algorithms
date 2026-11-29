"""
Edit distance

Given two strings start and target, you need to determine the minimum number of
operations required to convert the string start into the string target. The
operations you can use are:

Insert a character: Add any single character at any position in the string.

Delete a character: Remove any single character from the string.

Replace a character: Change any single character in the string to another
character.

The goal is to transform start into target using the fewest number of these
operations.

Example 1:
    Input: start = "planet", target = "plan"
    Output: 2
    Explanation:
        To transform "planet" into "plan", the following operations are
        required:
        1. Delete the character 'e': "planet" -> "plan"
        2. Delete the character 't': "plan" -> "plan"
        Thus, a total of 2 operations are needed.

Example 2:
    Input: start = "abcdefg", target = "azced"
    Output: 4
    Explanation:
        To transform "abcdefg" into "azced", the following operations are
        required:
        1. Replace 'b' with 'z': "abcdefg" -> "azcdefg"
        2. Delete 'd': "azcdefg" -> "azcefg"
        3. Delete 'f': "azcefg" -> "azceg"
        4. Replace 'g' with 'd': "azceg" -> "azced"
        Thus, a total of 4 operations are needed.

Constraints:
    1 <= start.length, target.length <= 1000

Worked example:
    1. For "cat" and "cut", c and t already match.
    2. Replace a with u to reach the target in one edit.

Source:
https://takeuforward.org/practice/dsa/edit-distance
"""

start = "horse"

target = "ros"

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: Distinct subsequences.
    """

    # Function to calculate the edit
    # distance between two strings
    def editDistanceUtil(self, S1, S2, i, j):
        # Base cases
        if i < 0:
            return j + 1
        if j < 0:
            return i + 1

        # If the characters at the current
        # positions match, no operation is needed
        if S1[i] == S2[j]:
            return 0 + self.editDistanceUtil(S1, S2, i - 1, j - 1)

        # Take minimum of three choices
        else:
            return 1 + min(self.editDistanceUtil(S1, S2, i - 1, j - 1),
                min(self.editDistanceUtil(S1, S2, i - 1, j),
                                      self.editDistanceUtil(S1, S2, i, j - 1)))

    # Function to calculate the minimum number of
    # operations required to transform start into target
    def editDistance(self, start, target):
        n = len(start)
        m = len(target)

        # Call the utility function with
        # the last indices of both strings
        return self.editDistanceUtil(start, target, n - 1, m - 1)

# SC: O(N+M).

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: Distinct subsequences.
    """

    # Function to calculate the edit
    # distance between two strings
    def editDistanceUtil(self, S1, S2, i, j, dp):
        # Base cases
        if i < 0:
            return j + 1
        if j < 0:
            return i + 1

        # If the result for this state has
        # already been calculated, return it
        if dp[i][j] != -1:
            return dp[i][j]

        # If the characters at the current
        # positions match, no operation is needed
        if S1[i] == S2[j]:
            dp[i][j] = 0 + self.editDistanceUtil(S1, S2, i - 1, j - 1, dp)
            return dp[i][j]
        # Take minimum of three choices
        else:
            dp[i][j] = 1 + min(self.editDistanceUtil(S1, S2, i - 1, j - 1, dp),
                min(self.editDistanceUtil(S1, S2, i - 1, j, dp),
                                      (
                                          self.editDistanceUtil(S1, S2, i, j -
                                          1, dp)))
                                      )
            return dp[i][j]

    # Function to calculate the minimum number of
    # operations required to transform start into target
    def editDistance(self, start, target):
        n = len(start)
        m = len(target)

        # Create a DP table to memoize results
        dp = [[-1] * m for _ in range(n)]

        # Call the utility function with
        # the last indices of both strings
        return self.editDistanceUtil(start, target, n - 1, m - 1, dp)

# TC: O(N*M).
# SC: O(N+M).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Distinct subsequences.
    """

    # Function to calculate the minimum number of
    # operations required to transform start into target
    def editDistance(self, start, target):
        n = len(start)
        m = len(target)

        # Create a DP table to store edit distances
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize the first row and column
        for i in range(n + 1):
            dp[i][0] = i
        for j in range(m + 1):
            dp[0][j] = j

        # Fill in the DP table
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                # If characters match, no additional cost
                if start[i - 1] == target[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # Take minimum of three choices
                    dp[i][j] = (
                        1 + min(dp[i - 1][j - 1], min(dp[i - 1][j], dp[i][j -
                        1]))
                    )

        # The value at dp[n][m] contains the edit distance
        return dp[n][m]

# TC: O(N*M).
# SC: O(N*M).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: Distinct subsequences.
    """

    # Function to calculate the minimum number of operations required
    # to transform string start into string target
    def editDistance(self, start: str, target: str) -> int:
        n, m = len(start), len(target)

        # Declare two arrays to store previous and current rows of edit
        # distances
        prev = [0] * (m + 1)
        cur = [0] * (m + 1)

        # Initialize the first row (base case: transforming "" to target[0..m])
        for j in range(m + 1):
            prev[j] = j

        # Calculate edit distances row by row
        for i in range(1, n + 1):
            # Initialize the first column of the current row (base case:
            # transforming start[0..i] to "")
            cur[0] = i

            for j in range(1, m + 1):
                # If characters match, no additional cost
                if start[i - 1] == target[j - 1]:
                    cur[j] = prev[j - 1]
                else:
                    # Take minimum of three choices (Insert, Delete, Substitute)
                    cur[j] = 1 + min(prev[j - 1], min(prev[j], cur[j - 1]))

            # After processing the current row, swap prev and cur to avoid
            # overwriting
            prev, cur = cur, prev

        # The value at prev[m] contains the final edit distance
        return prev[m]

# TC: O(N*M).
# SC: O(M).
