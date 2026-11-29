"""
Shortest common supersequence

Given two strings str1 and str2, find the shortest common supersequence.

The shortest common supersequence is the shortest string that contains both str1
and str2 as subsequences.

Note: The problem may have multiple valid answers. Since the return type is a
string, the judge will output 1 if your returned string is a valid shortest
common supersequence and 0 otherwise.

Example 1:
    Input: str1 = "mno", str2 = "nop"
    Output: "mnop"
    Explanation: The shortest common supersequence is "mnop". It contains "mno"
        as the first three characters and "nop" as the last three characters,
        thus including both strings as subsequences.

Example 2:
    Input: str1 = "dynamic", str2 = "program"
    Output: "dynprogramic"
    Explanation: The shortest common supersequence is "dynprogramic". It
        includes all characters from both "dynamic" and "program", with minimal
        overlap. For example, "dynamic" appears as "dyn...amic" and "program"
        appears as "...program..." within "dynprogramic".

Constraints:
    1 <= str1.length, str2.length <= 1000
    str1 and str2 consist of lowercase English letters.

Worked example:
    1. For "ab" and "bc", the common b can serve both strings.
    2. Return "abc", of minimum length 3.

Source:
https://takeuforward.org/practice/dsa/shortest-common-supersequence
"""

# =====================================================
# Tabulation:
# Approach: Build an LCS table and reconstruct both strings around shared.
# Pattern: Shared characters need only one copy in the supersequence.


class Solution:
    """
    Steps:
    - We will start from the right-most cell of the dp array, initially i=n and
      j=m. To form the string, we will work in a reverse manner.

    Related: Minimum insertions or deletions to convert string A to B.
    """

    # Function to find the shortest common supersequence
    def shortestCommonSupersequence(self, str1, str2):
        n = len(str1)
        m = len(str2)

        # Create a DP table initialized to 0
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Initialize the first row and column of the DP table
        for i in range(n + 1):
            dp[i][0] = 0
        for i in range(m + 1):
            dp[0][i] = 0

        # Fill the DP table
        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):
                if str1[ind1 - 1] == str2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]
                else:
                    dp[ind1][ind2] = max(dp[ind1 - 1][ind2], dp[ind1][ind2 - 1])

        # Reconstruct the shortest supersequence from DP table
        len_superseq = dp[n][m]
        i = n
        j = m

        index = len_superseq - 1
        ans = []

        # Build the shortest supersequence by backtracking
        while i > 0 and j > 0:
            if str1[i - 1] == str2[j - 1]:
                ans.append(str1[i - 1])
                index -= 1
                i -= 1
                j -= 1
            elif dp[i - 1][j] > dp[i][j - 1]:
                ans.append(str1[i - 1])
                i -= 1
            else:
                ans.append(str2[j - 1])
                j -= 1

        # Add remaining characters from str1 or str2
        while i > 0:
            ans.append(str1[i - 1])
            i -= 1
        while j > 0:
            ans.append(str2[j - 1])
            j -= 1

        # Reverse the result since we built it backwards
        ans.reverse()
        return ''.join(ans)

# TC: O(N*M).
# SC: O(N*M).
