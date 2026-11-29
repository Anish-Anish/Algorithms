"""
Count Number of Substrings

You are given a string s consisting of lowercase English letters from 'a' to
'j'.

A substring is considered valid if at most one character occurs an odd number of
times in that substring.

Return the total number of valid substrings in s.

A substring is a contiguous, non-empty sequence of characters within a string.

Example 1:
    Input: s = "aba"
    Output: 4
    Explanation:
        The valid substrings are "a", "b", "a", and "aba". Each contains at most
        one character with an odd frequency.

Example 2:
    Input: s = "aabb"
    Output: 9
    Explanation:
        There are 10 substrings in total. The only invalid substring is "ab",
        where both 'a' and 'b' occur an odd number of times. Hence, the answer
        is 9.

Constraints:
    1 <= s.length <= 10^5
    s consists only of lowercase English letters from 'a' to 'j'.

Worked example:
    1. For "aba", use a = 001 and b = 010. Prefix masks are 000, 001, 011, 010.
    2. At the last prefix, 010 matches the earlier 000 and 011 by one bit.
    3. Those matches count "aba" and the final "a". Earlier prefixes each add 1.
    4. The total is 4 because every valid substring has at most one odd count.

Source: https://takeuforward.org/practice/dsa/count-number-of-substring
"""

# =====================================================
# Brute Force:
# Approach: Two nested loops with a running parity mask.
# Pattern: One mask bit represents each letter with an odd count.


class SolutionBruteForce:
    """
    Steps:
    - Start a mask at zero for each possible left boundary.
    - Toggle the new letter as the right boundary moves.
    - Count masks with zero or one bit set.

    Related: Count subarrays with given xor K (Hashing).
    """

    # Returns the number of valid substrings.
    def countSubstrings(self, s: str) -> int:
        n: int = len(s)
        total: int = 0

        # Fix each possible start of the substring.
        for start in range(n):
            mask: int = 0

            # Extend the substring one character at a time.
            for end in range(start, n):
                bit: int = ord(s[end]) - ord("a")
                mask = mask ^ (1 << bit)

                # A mask with zero or one set bit represents a valid substring.
                if (mask & (mask - 1)) == 0:
                    total += 1

        return total

# TC: O(n^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Prefix parity XOR + frequency table for masks.
# Pattern: Equal prefix masks or masks differing by one bit define valid ranges.


class Solution:
    """
    Steps:
    - Seed the frequency table with the empty prefix mask.
    - For each new prefix, count its equal mask and ten one-bit variants.
    - Record the current mask after counting its earlier matches.

    Related: Count subarrays with given xor K (Hashing).
    """

    # Returns the number of valid substrings.
    def countSubstrings(self, s: str) -> int:
        frequency: list[int] = [0] * (1 << 10)
        frequency[0] = 1

        mask: int = 0
        total: int = 0

        # Process each character as the right boundary of substrings.
        for current in s:
            bit: int = ord(current) - ord("a")
            mask = mask ^ (1 << bit)

            total += frequency[mask]

            # Try each possible character as the only odd-frequency character.
            for toggle_bit in range(10):
                previous_mask: int = mask ^ (1 << toggle_bit)
                total += frequency[previous_mask]

            frequency[mask] += 1

        return total

# TC: O(10 * n), or O(n) for this alphabet.
# SC: O(2^10), or O(1) for this alphabet.
