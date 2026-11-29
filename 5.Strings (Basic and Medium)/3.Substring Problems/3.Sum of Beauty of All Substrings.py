"""
Sum of Beauty of All Substrings

The beauty of a string is defined as the difference between the frequency of the
most frequent character and the least frequent character (excluding characters
that do not appear) in that string.

Given a string s, return the sum of beauty values of all possible substrings of
s.

Example 1:
    Input: s = "xyx"
    Output: 1
    Explanation:
        The substrings with non-zero beauty are:
        - "xyx" → frequencies: x:2, y:1 → beauty = 2 - 1 = 1
        - "xy" → x:1, y:1 → beauty = 0
        - "yx" → y:1, x:1 → beauty = 0
        - "x" or "y" → beauty = 0
        Total sum = 1 (from "xyx") = 1

Example 2:
    Input: s = "aabcbaa"
    Output: 17
    Explanation:
        Various substrings such as "aabc", "bcba", etc., have non-zero beauty
        values. Summing all gives 17.

Constraints:
    1 <= s.length <= 500
    s consists of only lowercase English letters ('a' to 'z')

Worked example:
    1. For "xyx", fix the start at index 0. Try "x", "xy", then "xyx".
    2. Their beauties are 0, 0, and 2 - 1 = 1.
    3. All later starts add zero, so the total is 1.

Source: https://takeuforward.org/practice/dsa/sum-of-beauty-of-all-substrings
"""

# =====================================================
# Solution:
# Approach: Two nested loops + a 26-letter frequency array.
# Pattern: Extending a substring changes one count; ignore absent letters.


class Solution:
    """
    Steps:
    - Reset counts for each starting index.
    - As the end advances, update the count for the added letter.
    - Add the maximum minus minimum positive count to the total.

    Related: Count Number of Substrings.
    """

    # Function to calculate total beauty of all substrings
    def beautySum(self, s: str) -> int:
        # Variable to store total beauty
        total_beauty = 0

        # Loop through all starting indices
        for i in range(len(s)):
            # Frequency dictionary for each substring
            freq = [0] * 26

            # Expand the substring from i to j
            for j in range(i, len(s)):
                # Increment frequency
                freq[ord(s[j]) - ord('a')] += 1

                # Find max and min frequencies excluding zeros
                non_zero = [f for f in freq if f > 0]
                max_f = max(non_zero)
                min_f = min(non_zero)

                # Add beauty of current substring
                total_beauty += max_f - min_f

        # Return total sum
        return total_beauty

# TC: O(26 * n^2), or O(n^2) for this alphabet.
# SC: O(26), or O(1).
