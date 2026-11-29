"""
Longest Substring Without Repeating Characters

Given a string, S. Find the length of the longest substring without repeating
characters.

Example 1:
    Input: S = "abcddabac"
    Output: 4
    Explanation: The answer is "abcd" , with a length of 4.

Example 2:
    Input: S = "aaabbbccc"
    Output: 2
    Explanation: The answers are "ab" , "bc". Both have maximum length 2.

Constraints:
    1 <= S.length <= 5*10^4
    S contains only English lowercase letters.

Worked example:
    1. For s = "abcaef", the first "abc" has no repeats.
    2. The second 'a' forces the window start past the first 'a'.
    3. After adding 'e' and 'f', "bcaef" has five distinct characters and is the
       longest window.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Sliding Window / 2 Pointer / Longest and Smallest Window Problems
"""

# =====================================================
# Brute:
# Approach: Extend every start with a character-presence table.
# Pattern: Once a duplicate appears, extending that start keeps the duplicate.


class SolutionBrute:
    """
    Steps:
    - Reset a presence table for each starting index.
    - Extend until a repeated character appears and record the longest length.

    Related: Longest Substring With At Most K Distinct Characters.
    """

    def longestNonRepeatingSubstring(self, s):
        # Length of the input string
        n = len(s)

        # Variable to store max length
        maxLen = 0

        # Iterate through all possible
        # starting points of the substring
        for i in range(n):

            # Hash to track characters in
            # the current substring window
            # Assuming extended ASCII characters
            hash_set = [0] * 256

            for j in range(i, n):

                # If s[j] is already in the
                # current substring window
                if hash_set[ord(s[j])] == 1:
                    break

                # Update the hash_set to mark s[j]
                # as present in the current window
                hash_set[ord(s[j])] = 1

                # Calculate the length of
                # the current substring
                current_len = j - i + 1

                # Update maxLen if the current
                # substring length is greater
                maxLen = max(maxLen, current_len)

        # Return the maximum length
        return maxLen

# SC: O(256).

# =====================================================
# Optimal:
# Approach: Use last-seen positions to jump the left pointer.
# Pattern: A repeat inside the window tells you exactly where to move left.


class Solution:
    """
    Steps:
    - Store the last index for each character.
    - On a repeat, move left past the previous index if it is still in the
      window.

    Related: Longest Substring With At Most K Distinct Characters.
    """

    # Function to find the longest substring
    # without repeating characters
    def longestNonRepeatingSubstring(self, s):
        n = len(s)

        # Assuming all ASCII characters
        HashLen = 256

        # Hash table to store last
        # occurrence of each character
        hash = [-1] * HashLen

        l, r, maxLen = 0, 0, 0
        while r < n:
            # If current character s[r]
            # is already in the substring
            if hash[ord(s[r])] != -1:
                # Move left pointer to the right
                # of the last occurrence of s[r]
                l = max(hash[ord(s[r])] + 1, l)

            # Calculate the current substring length
            current_len = r - l + 1

            # Update maximum length found so far
            maxLen = max(current_len, maxLen)

            # Store the index of the current
            # character in the hash table
            hash[ord(s[r])] = r

            # Move right pointer to next position
            r += 1

        # Return the maximum length found
        return maxLen

# TC: O(N).
# SC: O(256).
