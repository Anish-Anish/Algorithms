"""
Minimum Window Subsequence

Given strings s1 and s2, return the minimum contiguous substring part of s1, so
that s2 is a subsequence of the part.

If there is no such window in s1 that covers all characters in s2, return the
empty string "". If there are multiple such minimum-length windows, return the
one with the left-most starting index.

Example 1:
    Input: s1 = "abcdebdde", s2 = "bde"
    Output: "bcde"
    Explanation:
        "bcde" is the answer because it occurs before "bdde" which has the same
        length.
        "deb" is not a smaller window because the elements of s2 in the window
        must occur in order.

Example 2:
    Input: s1 = "jmeqsiwvaovvnbstl", s2 = "u"
    Output: ""

Constraints:
    1 <= s1.length <= 2 * 10^4
    1 <= s2.length <= 100
    s1 and s2 consist of lowercase English letters.

Worked example:
    1. For s1 = "baabxcy" and s2 = "abc", match a, b, and c at indices 1, 3, and
       5.
    2. Starting at the later a at index 2 still matches b and c at 3 and 5.
    3. That shortens the window to "abxc" while preserving the target order.

Source:
https://takeuforward.org/practice/dsa/minimum-window-subsequence
"""

# =====================================================
# Tabulation:
# Approach: Bottom-up DP over both string prefixes.
# Pattern: Track the best window ending here for each matched target prefix.


class SolutionTabulation:
    """
    Steps:
    - Extend the previous window one character at a time, advancing the target
      prefix on a match.
    - Record the shortest window that contains the full subsequence.

    Related: Minimum Window Substring.
    """

    def minWindow(self, s1: str, s2: str) -> str:
        n, m = len(s1), len(s2)

        # Declaring a DP table where dp[i][j] represents
        # the minimum length of a substring of s1 ending at
        # index i - 1 that contains b[j] as a subsequence.
        # It is initialized with a large value (1000000000) to
        # represent an invalid state.
        dp = [[1000000000] * (m + 1) for _ in range(n + 1)]

        # Base case: An empty prefix of s2 is always
        # contained in any prefix of s1.
        # Therefore, dp[i][0] = 0 for all valid i.
        dp[0][0] = 0

        # Variables to store the minimum length found and the ending index
        # of the substring that satisfies the condition.
        end, length = 0, n + 1

        # Filling the DP table using bottom-up dynamic programming.
        for i in range(1, n + 1):
            dp[i][0] = 0
            for j in range(1, m + 1):
                # If s1[i - 1] matches s2[j - 1],
                # then the current state depends on dp[i - 1][j - 1],
                # meaning the previous state without this character.
                # Otherwise, the current state carries forward dp[i - 1][j],
                # keeping the same subsequence without adding the
                # current character.
                dp[i][j] = 1 + (
                    dp[i - 1][j - 1]
                    if s1[i - 1] == s2[j - 1]
                    else dp[i - 1][j]
                )

            # If a valid substring is found that contains s2 as a subsequence
            # and its length is smaller than the previously recorded length,
            # update the length and the ending index.
            if dp[i][m] < length:
                length = dp[i][m]
                end = i

        # If no valid substring is found, return an empty string.
        # Otherwise, extract and return the substring
        # from s1 that meets the criteria.
        return "" if length > n else s1[end - length:end]

# TC: O(n⋅m).
# SC: O(n⋅m).

# =====================================================
# Space Optimization:
# Approach: Rolling rows for the same prefix DP.
# Pattern: Only the previous row is needed to compute the current row.


class SolutionSpaceOptimization:
    """
    Steps:
    - Keep one row for the previous source prefix and one for the current
      prefix.
    - Update the answer whenever the whole target fits in a shorter window.

    Related: Minimum Window Substring.
    """

    def minWindow(self, s1: str, s2: str) -> str:
        n, m = len(s1), len(s2)

        # Two arrays are used to store the previous and current
        # layers of the DP table. The first array `f` represents
        # dp[i - 1] (previous layer), initialized with a large value
        # to represent an invalid state, except for f[0] which is set to 0.
        # The second array `g` represents dp[i] (current layer).
        f = [1000000000] * (m + 1)
        f[0] = 0
        g = [0] * (m + 1)

        # Variables to track the minimum length of the
        # substring found and the ending
        # index of the substring that satisfies the required condition.
        end, length = 0, n + 1

        # Iterating over each character of `s1` to
        # fill the DP table layer by layer.
        for i in range(1, n + 1):

            # The base case: an empty prefix of `s2` is
            # always contained in any prefix of `s1`.
            # Therefore, g[0] is always set to 0.
            g[0] = 0

            # Iterating over each character of `s2` to compute the DP
            # transitions.
            for j in range(1, m + 1):

                # If the current character of `s1` matches the
                # current character of `s2`,the shortest valid
                # substring length is derived from `f[j - 1]`,
                # which considers the previous state without this character.
                # Otherwise, the value is inherited from `f[j]`,
                # keeping the same subsequence without adding the
                # current character. The `+1` accounts for the
                # newly included character in `s1`.
                g[j] = 1 + (f[j - 1] if s1[i - 1] == s2[j - 1] else f[j])

            # Updating `f` to store the computed values of `g` for the next
            # iteration.
            f = g[:]

            # If a valid substring is found that contains `s2`
            # as a subsequence and its length is smaller than
            # the previously recorded length, update the length
            # and the ending index.
            if f[m] < length:
                length = f[m]
                end = i

        # If no valid substring is found, return an empty string.
        # Otherwise, extract and return the substring from
        # `s1` that meets the criteria.
        return "" if length > n else s1[end - length:end]

# TC: O(n⋅m).
# SC: O(m).

# =====================================================
# Greedy:
# Approach: Index each character and advance one cursor per target position.
# Pattern: The earliest next match also gives the earliest possible finish.


class Solution:
    """
    Steps:
    - Build sorted occurrence lists from the source string.
    - For successive starts, find each target character after the previous match
      and track the shortest window.

    Related: Minimum Window Substring.
    """

    def minWindow(self, s1: str, s2: str) -> str:
        n, m = len(s1), len(s2)

        # This variable will store the final answer, which is the smallest
        # window in `s1` that contains `s2` as a subsequence.
        answer = ""

        # A hashmap is used to store all the indices where each character
        # appears in `s1`. The key is the character, and the value is a
        # list containing all positions where the character appears.
        from collections import defaultdict
        indices = defaultdict(list)

        # Iterating through `s1` and storing the indices of each character
        # in the hashmap. This will help in efficiently locating the required
        # sequence of indices.
        for i, c in enumerate(s1):
            indices[c].append(i)

        # A list `ind` of size `m` is used to track the positions in
        # the `indices` array while searching for the subsequence in `s1`.
        # Each `ind[j]` will point to the current index being checked
        # for `s2[j]` in `s1`.
        ind = [0] * m

        # Iterating through each possible starting position in `s1`. The goal
        # is to find the smallest possible window starting from this position
        # that contains `s2` as a subsequence.
        for start in range(n):

            # The `prev` variable keeps track of the last index in `s1`
            # where a character of `s2` was found. It is initialized as
            # `start - 1` so that the search for the first character
            # begins from `start`.
            prev = start - 1

            # Iterating through each character of `s2` to find the
            # corresponding indices in `s1` in order.
            for j in range(m):

                # If the current character of `s2` does not exist in `s1`,
                # it is impossible to find a valid subsequence, so return
                # an empty string immediately.
                if s2[j] not in indices:
                    return ""

                # Fetching the list of indices where `s2[j]` appears in `s1`.
                # This list is stored in `curIndices` for efficient lookup.
                curIndices = indices[s2[j]]

                # Moving the pointer `ind[j]` to find the smallest valid index
                # in `curIndices` that appears after `prev`. This ensures that
                # the subsequence is found in the correct order.
                while ind[j] < len(curIndices) and curIndices[ind[j]] <= prev:
                    ind[j] += 1

                # If `ind[j]` reaches the end of `curIndices`, it means no
                # valid position was found for `s2[j]`, and the current
                # `start` is not a valid starting point for a subsequence.
                if ind[j] == len(curIndices):
                    return answer

                prev = curIndices[ind[j]]

            # If a valid subsequence is found, update `answer` if it is smaller.
            if not answer or prev - start + 1 < len(answer):
                answer = s1[start:prev + 1]

        return answer

# TC: O(n⋅m).
# SC: O(n).
