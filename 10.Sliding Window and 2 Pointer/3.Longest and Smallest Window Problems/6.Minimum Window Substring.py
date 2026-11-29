"""
Minimum Window Substring

Given two strings s and t. Find the smallest window substring of s that includes
all characters in t (including duplicates) , in the window. Return the empty
string "" if no such substring exists.

Example 1:
    Input: s = "ADOBECODEBANC" , t = "ABC"
    Output: "BANC"
    Explanation: The minimum window substring of string s that contains the
        string t is "BANC".

Example 2:
    Input: s = "a" , t = "a"
    Output: "a"
    Explanation: The complete string is the minimum window

Constraints:
    1 <= n , m <= 10^5
    n = s.length
    m = t.length
    string s and t consist of uppercase and lowercase letters.

Worked example:
    1. For s = "bbeaabc" and t = "aab", the prefix "bbeaa" first covers both a's
       and one b.
    2. When the later b arrives, the surplus leading characters can be removed.
    3. The shortest cover is "aab", containing two a's and one b.

Source:
https://takeuforward.org/practice/dsa/minimum-window-substring-
"""

# =====================================================
# Brute:
# Approach: Try every start against a fresh target frequency table.
# Pattern: A target frequency table counts duplicate requirements separately.


class SolutionBrute:
    """
    Steps:
    - Fill a new table with the target counts for each left endpoint.
    - Extend until all target occurrences match, and compare with the best
      window.

    Related: Minimum Window Subsequence.
    """

    # Function to find the minimum length substring
    # in string s that contains all characters from string t.
    def minWindow(self, s: str, t: str) -> str:

        # Variable to store the minimum
        # length of substring found
        minLen = float('inf')

        # Variable to store the starting index
        # of the minimum length substring
        sIndex = -1

        # Iterate through string s
        for i in range(len(s)):
            # Reset list for counting current window. List to
            # count frequencies of characters in string t
            hash = [0] * 256
            for c in t:
                hash[ord(c)] += 1

            count = 0;

            # Iterate through current window
            for j in range(i, len(s)):
                if hash[ord(s[j])] > 0:
                    count += 1
                hash[ord(s[j])] -= 1

                # If all characters from t
                # are found in current window
                if count == len(t):

                    # Update minLen and sIndex
                    # if current window is smaller
                    if j - i + 1 < minLen:
                        minLen = j - i + 1
                        sIndex = i

                    break

        # Return the minimum length substring from s
        return s[sIndex:sIndex + minLen] if sIndex != -1 else ""

# SC: O(256).

# =====================================================
# Optimal:
# Approach: Sliding window with remaining target counts.
# Pattern: Once all requirements are met, shrink to find the shortest cover.


class Solution:
    """
    Steps:
    - Consume each new character and count it when it satisfies a deficit.
    - While the target is covered, record the current window and remove from the
      left.

    Related: Minimum Window Subsequence.
    """

    # Function to find the minimum length
    # substring in string s that contains
    # all characters from string t.
    def minWindow(self, s: str, t: str) -> str:

        # Variable to store the minimum
        # length of substring found
        minLen = float('inf')

        # Variable to store the starting index
        # of the minimum length substring
        sIndex = -1

        # Array to count frequencies
        # of characters in string t
        hash = [0] * 256

        # Count the frequencies of characters in t
        for c in t:
            hash[ord(c)] += 1

        count = 0
        l, r = 0, 0

        # Iterate through current window
        while r < len(s):
            # Include the current character in the window
            if hash[ord(s[r])] > 0:
                count += 1
            hash[ord(s[r])] -= 1

            # If all characters from t
            # are found in current window
            while count == len(t):

                # Update minLen and sIndex
                # if current window is smaller
                if r - l + 1 < minLen:
                    minLen = r - l + 1
                    sIndex = l

                # Remove leftmost character from window
                hash[ord(s[l])] += 1
                if hash[ord(s[l])] > 0:
                    count -= 1
                l += 1
            r += 1

        # Return minimum length substring from s
        return s[sIndex:sIndex + minLen] if sIndex != -1 else ""

# TC: O(2N + M).
# SC: O(256).
