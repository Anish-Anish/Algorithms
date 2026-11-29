"""
Word Break

Given a string s and a dictionary of strings wordDict, return true if s can be
segmented into a space-separated sequence of one or more dictionary words
otherwise return false.

Note : The same word in dictionary can be used multiple times in segmentation.

Example 1:
    Input: s = "takeuforward" , wordDict = ["take" , "forward" , "you", "u"]
    Output: true
    Explanation: Return true because "takeuforward" can be segmented as "take" ,
        "u" , "forward".

Example 2:
    Input: s = "applepineapple" , wordDict = ["apple"]
    Output: false
    Explanation: Return false because "applepineapple" can be segmented as
        "apple" , "pine" , "apple" but here we do not have "pine" word in
        dictionary.

Constraints:
    1 <= s.length <= 300
    1 <= wordDict.length <= 1000
    1 <= wordDict[i].length <= 20
    s and wordDict[i] consist only of English lowercase letters.
    All strings in wordDict are unique.

Worked example:
    1. With "leetcode" and dictionary ["leet", "code"], mark position 4 after
       "leet".
    2. From that cut, "code" marks the end, so the string can be segmented.

Source:
https://takeuforward.org/practice/dsa/word-break
"""

s = "catsanddog"

# =====================================================
# Solution:
# Approach: Mark each prefix that ends at a valid dictionary cut.
# Pattern: A word break can extend only a prefix already known to be.


class Solution:
    """
    Steps:
    - Convert the dictionary into a set for O(1) lookups.
    - Create a DP array dp of size n + 1, initialized to false.
    - Set dp[0] = true because the empty prefix is always valid.

    Related: Wildcard matching.
    """

    def wordBreak(self, s, wordDict):
        word_set = set(wordDict)
        n = len(s)

        dp = [False] * (n + 1)
        dp[0] = True

        max_len = max(len(w) for w in wordDict)

        for i in range(n):
            if not dp[i]:
                continue
            for l in range(1, max_len + 1):
                if i + l <= n and s[i:i+l] in word_set:
                    dp[i + l] = True

        return dp[n]

# TC: O(n × L).
# SC: O(n).
