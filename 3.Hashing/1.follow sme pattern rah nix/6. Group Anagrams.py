"""Group Anagrams
Given an array of strings strs, group the words that are anagrams of each other.

An anagram is a word formed by rearranging the letters of another word using all the original letters exactly once.

You may return the groups in any order.
Example 1
Input:
strs = ["race", "care", "acre", "bake", "beak", "keep"]



Output:
[["race", "care", "acre"], ["bake", "beak"], ["keep"]]



Explanation:
- "race", "care", and "acre" are anagrams and can be rearranged to form each other.
- "bake" and "beak" are anagrams and form another group.
- "keep" does not have any anagrams in the list and forms its own group.
Example 2
Input:
strs = ["bob", "obb", "boo", "oob", "bbo"]



Output:
[["bob", "obb", "bbo"], ["boo", "oob"]]



Explanation:
- "bob", "obb", and "bbo" are anagrams and can be rearranged to form each other.
- "boo" and "oob" are anagrams and form another group.
Constraints
- 1 <= strs.length <= 10^4
- 0 <= strs[i].length <= 100"""

# -----------------------
# Optimal

class Solution:
    def groupAnagrams(self, strs):

        prefixMap = {}

        for word in strs:

            freq = [0] * 26

            for char in word:
                freq[ord(char) - ord('a')] += 1

            key = tuple(freq)

            if key not in prefixMap:
                prefixMap[key] = []

            prefixMap[key].append(word)

        return list(prefixMap.values())