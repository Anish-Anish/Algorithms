"""
Palindrome partitioning II

Given a string s, partition s such that every substring of the partition is a
palindrome.Return the minimum cuts needed for a palindrome partitioning of s.

Example 1:
    Input: s = "aab"
    Output: 1
    Explanation: The palindrome partitioning ["aa", "b"] could be produced using
        1 cut.

Example 2:
    Input: s = "abaaba"
    Output: 0
    Explanation: The complete string can be considered as a partition as the
        string itself is palindrome.
        There are other ways to partition the string but it requires more number
        of cuts.

Constraints:
    1 <= s.length <= 2000
    s consist of only lowercase English letters

Worked example:
    1. For "aab", "aa" is a palindromic prefix and "b" is already a palindrome.
    2. Cut once between them.

Source:
https://takeuforward.org/practice/dsa/palindrome-partitioning-ii-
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

    Related: Burst balloons.
    """

    # Function to check if substring is a palindrome.
    def isPalindrome(self, i, j, s):
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True

    # Recursive function to find the minimum
    # number of partitions to make palindromes.
    def minPartitions(self, i, n, s):
        # Base case: If we've reached the end of string.
        if i == n:
            return 0

        minCost = float('inf')
        # Consider all possible substrings
        # starting from the current index.
        for j in range(i, n):
            if self.isPalindrome(i, j, s):
                # If the substring is a palindrome,
                # calculate the cost and minimize it.
                cost = 1 + self.minPartitions(j + 1, n, s)
                minCost = min(minCost, cost)
        # Return the result
        return minCost

    # Main function to find the minimum number
    # of partitions for palindrome partitioning.
    def minCut(self, s):
        n = len(s)
        # Calling recursive function and subtracting
        # 1 as it counts partitions, not cuts.
        return self.minPartitions(0, n, s) - 1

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

    Related: Burst balloons.
    """

    # Function to check if substring is a palindrome.
    def isPalindrome(self, i, j, s):
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True

    # Recursive function to find the minimum
    # number of partitions to make palindromes.
    def minPartitions(self, i, n, s, dp):
        # Base case: If we've reached the end of string.
        if i == n:
            return 0

        # Check if the subproblem is already solved
        if dp[i] != -1:
            return dp[i]

        minCost = float('inf')
        # Consider all possible substrings
        # starting from the current index.
        for j in range(i, n):
            if self.isPalindrome(i, j, s):
                # If the substring is a palindrome,
                # calculate the cost and minimize it.
                cost = 1 + self.minPartitions(j + 1, n, s, dp)
                minCost = min(minCost, cost)

        # Return the result
        dp[i] = minCost
        return minCost

    # Main function to find the minimum number
    # of partitions for palindrome partitioning.
    def minCut(self, s):
        n = len(s)
        dp = [-1] * n

        # Calling recursive function and subtracting
        # 1 as it counts partitions, not cuts.
        return self.minPartitions(0, n, s, dp) - 1

# SC: O(N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class Solution:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: Burst balloons.
    """

    # Function to check if substring is a palindrome.
    def isPalindrome(self, i, j, s):
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True

    # Function to find the minimum number
    # of partitions for palindrome partitioning.
    def minCut(self, s):
        n = len(s)

        # Create a DP array to store
        # the minimum number of partitions.
        dp = [0] * (n + 1)

        # Initialize the last element to 0.
        dp[n] = 0

        # Loop through the string in reverse order.
        for i in range(n - 1, -1, -1):
            minCost = float('inf')

            # Consider all possible substrings
            # starting from the current index.
            for j in range(i, n):
                if self.isPalindrome(i, j, s):
                    # If the substring is a palindrome,
                    # calculate the cost and minimize it.
                    cost = 1 + dp[j + 1]
                    minCost = min(minCost, cost)

            dp[i] = minCost

        # Subtract 1 as it counts partitions, not cuts.
        return dp[0] - 1

# SC: O(N).
