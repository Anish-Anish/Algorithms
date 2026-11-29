"""
Number of Substrings Containing All Three Characters

Given a string s , consisting only of characters 'a' , 'b' , 'c'. Find the
number of substrings that contain at least one occurrence of all these
characters 'a' , 'b' , 'c'.

Example 1:
    Input: s = "abcba"
    Output: 5
    Explanation: The substrings containing at least one occurrence of the
        characters 'a' , 'b' , 'c' are "abc" , "abcb" , "abcba" , "bcba" ,
        "cba".

Example 2:
    Input: s = "ccabcc"
    Output: 8
    Explanation: The substrings containing at least one occurrence of the
        characters 'a' , 'b' , 'c' are "ccab" , "ccabc" , "ccabcc" , "cab" ,
        "cabc" , "cabcc" , "abc" , "abcc".

Constraints:
    1 <= s.length <= 5*10^4
    s consist only of characters 'a' , 'b' , 'c'.

Worked example:
    1. For s = "abca", the first complete cover ends at the first c, giving
       "abc".
    2. At the last a, the last positions of a, b, c are 3, 1, 2. Starts 0 and 1
       both work.
    3. Count "abc", "abca", and "bca" for a total of 3.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Sliding Window / 2 Pointer / Counting Subarrays / Substrings Problems
"""

# =====================================================
# Brute:
# Approach: Try all start and end positions with three presence flags.
# Pattern: Three flags are sufficient to check coverage of this fixed alphabet.


class SolutionBrute:
    """
    Steps:
    - For each new start, clear the three flags.
    - Set the appropriate flag on each extension and count substrings with all
      three set.

    Related: Subarrays with K Different Integers.
    """

    # Function to find the number of substrings
    # containing all characters 'a', 'b', 'c' in string s.
    def numberOfSubstrings(self, s: str) -> int:
        count = 0

        # Iterate through each starting point of substring
        for i in range(len(s)):

            # Array to track presence of 'a', 'b', 'c'
            hash = [0, 0, 0]

            # Iterate through each ending point of substring
            for j in range(i, len(s)):

                # Mark current character in hash
                hash[ord(s[j]) - ord('a')] = 1

                # Check if all characters 'a', 'b', 'c' are present
                if sum(hash) == 3:

                    # Increment count for valid substring
                    count += 1

        # Return the total count of substrings
        return count

# SC: O(1).

# =====================================================
# Optimal:
# Approach: Count valid starts using the last index of each character.
# Pattern: The earliest of the three last occurrences bounds valid starts.


class Solution:
    """
    Steps:
    - Update the last index of the current character.
    - Once all three are seen, add one plus the smallest last index.

    Related: Subarrays with K Different Integers.
    """

    # Function to find the number of substrings
    # containing all characters 'a', 'b', 'c' in string s.
    def numberOfSubstrings(self, s: str) -> int:

        # Array to store the last seen
        # index of characters 'a', 'b', 'c'
        last_seen = [-1, -1, -1]

        count = 0

        # Iterate through each character in string s
        for i in range(len(s)):

            # Update last_seen index
            # for current character
            last_seen[ord(s[i]) - ord('a')] = i

            # Check if all characters 'a',
            # 'b', 'c' have been seen
            if last_seen[0] != -1 and last_seen[1] != -1 and last_seen[2] != -1:

                # Count valid substrings
                # ending at current index
                count += 1 + min(last_seen[0], last_seen[1], last_seen[2])

        # Return the total count of substrings
        return count

# TC: O(N).
# SC: O(1).
