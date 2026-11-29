"""
Longest Repeating Character Replacement

Given an integer k and a string s, any character in the string can be selected
and changed to any other uppercase English character. This operation can be
performed up to k times. After completing these steps, return the length of the
longest substring that contains the same letter.

Example 1:
    Input: s = "BAABAABBBAAA" , k = 2
    Output: 6
    Explanation: we can change the B present at index 0 , 3 (0 base indexing) to
        A.
        The new string is "AAAAAABBBAAA".
        The substring "AAAAAA" is the longest substring having same letter with
        length 6.

Example 2:
    Input: s = "AABABBA" , k = 1
    Output: 4
    Explanation: The underlined characters are changed in the new string
        obtained.
        The new string is "AABBBBA". The substring "BBBB" is the answer.
        There are other ways to achieve this answer.

Constraints:
    1 <= s.length <= 10^5
    0 <= k <= s.length
    s contains only English uppercase letters.

Worked example:
    1. For s = "AAABABB" and k = 1, the first five characters are "AAABA".
    2. The most frequent letter A occurs four times, so replacing one B makes
       five As.
    3. Either length-six window needs at least two replacements, so the maximum
       is 5.

Source:
https://takeuforward.org/practice/dsa/longest-repeating-character-replacement
"""

# =====================================================
# Brute:
# Approach: Try every start and track its highest character frequency.
# Pattern: Changing every minority character makes the whole window uniform.


class SolutionBrute:
    """
    Steps:
    - Extend each start, updating character counts and the highest count.
    - Stop when window length minus that count exceeds k.

    Related: Max Consecutive Ones III.
    """

    # Function to find the longest substring
    # with at most k characters replaced.
    def characterReplacement(self, s: str, k: int) -> int:

        # Variable to store the maximum
        # length of substring found
        maxLen = 0

        # Iterate through each starting point of the substring
        for i in range(len(s)):

            # Initialize hash array for character frequencies
            hash = [0] * 26

            # Variable to track the maximum frequency of
            # any single character in the current window
            maxFreq = 0

            for j in range(i, len(s)):

                # Update frequency of current
                # character in the hash array
                hash[ord(s[j]) - ord('A')] += 1

                # Update max frequency encountered
                maxFreq = max(maxFreq, hash[ord(s[j]) - ord('A')])

                # Calculate the number of changes needed to make
                changes = (j - i + 1) - maxFreq

                # If the number of changes is less than or
                # equal to k, the current window is valid
                if changes <= k:
                    maxLen = max(maxLen, j - i + 1)
                else:
                    break

        # Return the maximum length of substring
        # with at most k characters replaced
        return maxLen

# SC: O(26).

# =====================================================
# Better:
# Approach: Sliding window with an exact maximum frequency.
# Pattern: Restore the replacement budget before scoring a window.


class SolutionBetter:
    """
    Steps:
    - Grow the window and count each character.
    - If too many changes are needed, shrink and recompute the max frequency.

    Related: Max Consecutive Ones III.
    """

    # Function to find the longest substring
    # with at most k characters replaced
    def characterReplacement(self, s: str, k: int) -> int:

        # Variable to store the maximum
        # length of substring found
        maxLen = 0

        # Variable to track the maximum frequency
        # of any single character in the current window
        maxFreq = 0

        # Pointers to maintain the current window [l, r]
        l = 0
        r = 0

        # Hash array to count frequencies of characters
        hash = [0] * 26

        # Iterate through each starting point of substring
        while r < len(s):

            # Update frequency of current
            # character in the hash array
            hash[ord(s[r]) - ord('A')] += 1

            # Update max frequency encountered
            maxFreq = max(maxFreq, hash[ord(s[r]) - ord('A')])

            # Check if current window is invalid
            while (r - l + 1) - maxFreq > k:

                # Slide the left pointer to
                # make the window valid again
                hash[ord(s[l]) - ord('A')] -= 1

                # Recalculate maxFreq for current window
                maxFreq = 0
                for i in range(26):
                    maxFreq = max(maxFreq, hash[i])

                # Move left pointer forward
                l += 1

            # Update maxLen with the length
            # of the current valid substring
            maxLen = max(maxLen, r - l + 1)

            # Move right pointer forward to expand window
            r += 1

        # Return the maximum length of substring
        # with at most k characters replaced
        return maxLen

# TC: O((N+N) * 26).
# SC: O(26).

# =====================================================
# Optimal:
# Approach: Sliding window with a running high-water mark for frequency.
# Pattern: A longest-window search can keep the highest frequency seen so far.


class Solution:
    """
    Steps:
    - Update the stored maximum on each addition without recomputing on removal.
    - Move left once when width minus that maximum exceeds k and track the best
      width.

    Related: Max Consecutive Ones III.
    """

    # Function to find the longest substring
    # with at most k characters replaced
    def characterReplacement(self, s: str, k: int) -> int:

        # Variable to store the maximum
        # length of substring found
        maxLen = 0

        # Variable to track the maximum frequency
        # of any single character in the current window
        maxFreq = 0

        # Pointers to maintain the current window [l, r]
        l = 0
        r = 0

        # Hash array to count frequencies of characters
        hash = [0] * 26

        # Iterate through each starting point of substring
        while r < len(s):

            # Update frequency of current
            # character in the hash array
            hash[ord(s[r]) - 65] += 1

            # Update max frequency encountered
            maxFreq = max(maxFreq, hash[ord(s[r]) - 65])

            # Check if current window is invalid
            if (r - l + 1) - maxFreq > k:

                # Slide the left pointer to
                # make the window valid again
                hash[ord(s[l]) - ord('A')] -= 1

                # Move left pointer forward
                l += 1

            # Update maxLen with the length
            # of the current valid substring
            maxLen = max(maxLen, r - l + 1)

            # Move right pointer forward to expand window
            r += 1

        # Return the maximum length of substring
        # with at most k characters replaced
        return maxLen

# TC: O(N).
# SC: O(26).
