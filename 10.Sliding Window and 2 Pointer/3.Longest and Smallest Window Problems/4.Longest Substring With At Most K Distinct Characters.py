"""
Longest Substring With At Most K Distinct Characters

Given a string s and an integer k. Find the length of the longest substring with
at most k distinct characters.

Example 1:
    Input: s = "aababbcaacc" , k = 2
    Output: 6
    Explanation: The longest substring with at most two distinct characters is
        "aababb".
        The length of the string 6.

Example 2:
    Input: s = "abcddefg" , k = 3
    Output: 4
    Explanation: The longest substring with at most three distinct characters is
        "bcdd".
        The length of the string 4.

Constraints:
    1 <= s.length <= 10^5
    1 <= k <= 26

Worked example:
    1. For s = "eceba" and k = 2, start with "ece", which has types e and c.
    2. Adding b makes three types. Drop characters on the left until the count
       is back to two.
    3. The best length remains 3, from "ece".

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Sliding Window / 2 Pointer / Longest and Smallest Window Problems
"""

# =====================================================
# Brute:
# Approach: Try every start and count distinct characters.
# Pattern: Distinct counts cannot fall while a fixed-start window grows.


class SolutionBrute:
    """
    Steps:
    - Clear the frequency map for each new start.
    - Extend while the number of distinct characters stays at most k.

    Related: Fruit Into Baskets.
    """

    # Function to find the maximum length of
    # substring with at most k distinct characters
    def kDistinctChar(self, s: str, k: int) -> int:

        # Variable to store the
        # maximum length of substring
        maxLen = 0

        # Dictionary to track the count of each
        # character in the current window
        mpp = {}

        # Iterate through each starting
        # point of the substring
        for i in range(len(s)):
            # Clear dictionary for a new starting point
            mpp.clear()

            for j in range(i, len(s)):

                # Add the current character to the dictionary
                if s[j] in mpp:
                    mpp[s[j]] += 1
                else:
                    mpp[s[j]] = 1

                # Check if the number of distinct
                # characters is within the limit
                if len(mpp) <= k:

                    # Calculate the length of
                    # the current valid substring
                    maxLen = max(maxLen, j - i + 1)
                else:
                    break

        # Return the maximum length found
        return maxLen

# SC: O(k).

# =====================================================
# Better:
# Approach: Sliding window with a frequency map and full shrink.
# Pattern: A type leaves the window when its count reaches zero.


class SolutionBetter:
    """
    Steps:
    - Add the new right character.
    - Move left and remove zero counts until the window has at most k types.

    Related: Fruit Into Baskets.
    """

    # Function to find the length of the longest
    # substring with at most k distinct characters
    def kDistinctChar(self, s, k):

        # Initialize left pointer, right pointer,
        # and maximum length of substring
        l, r, maxLen = 0, 0, 0

        # Hash map to store character frequencies
        mpp = {}

        while r < len(s):

            # Increment frequency of current character
            if s[r] in mpp:
                mpp[s[r]] += 1
            else:
                mpp[s[r]] = 1

            # If the number of distinct characters
            # exceeds k, shrink the window from the left
            while len(mpp) > k:

                # Decrement frequency of character at left pointer
                mpp[s[l]] -= 1
                if mpp[s[l]] == 0:

                    # Remove character from map
                    # if its frequency becomes zero
                    del mpp[s[l]]

                # Move left pointer to the right
                l += 1

            # Update maximum length of substring with
            # at most k distinct characters found so far
            if len(mpp) <= k:
                maxLen = max(maxLen, r - l + 1)

            # Move right pointer
            r += 1

        # Return the maximum length found
        return maxLen

# TC: O(2N).
# SC: O(k).

# =====================================================
# Optimal:
# Approach: Sliding window that shrinks by one when over k types.
# Pattern: A longest-window search can hold its width during invalid steps.


class Solution:
    """
    Steps:
    - Add each right character and remove one left character if over the limit.
    - Record the length only when the frequency map has at most k keys.

    Related: Fruit Into Baskets.
    """

    # Function to find the maximum length of
    # substring with at most k distinct characters
    def kDistinctChar(self, s, k):

        # Length of the input string
        n = len(s)

        # Variable to store the
        # maximum length of substring
        maxLen = 0

        # Map to track the count of each
        # character in the current window
        mpp = {}

        # Pointers for the sliding window approach
        l, r = 0, 0

        while r < n:
            charR = s[r]
            mpp[charR] = mpp.get(charR, 0) + 1

            # If number of different characters exceeds
            # k, shrink the window from the left
            if len(mpp) > k:
                charL = s[l]
                mpp[charL] -= 1
                if mpp[charL] == 0:
                    del mpp[charL]
                l += 1

            # If number of different characters
            # is at most k, update maxLen
            if len(mpp) <= k:
                maxLen = max(maxLen, r - l + 1)

            r += 1

        # Return the maximum length
        return maxLen

# TC: O(N).
# SC: O(d), where d is the number of distinct input values.
