"""
Maximum XOR of two numbers in an array

Given an integer array nums, return the maximum result of nums[i] XOR nums[j],
where 0 <= i <= j < n.

Example 1:
    Input: nums = [3, 9, 10, 5, 1]
    Output: 15
    Explanation:
        The maximum XOR value is 10 XOR 5 => 15.

Example 2:
    Input: nums = [26, 49, 30, 15, 69]
    Output: 116
    Explanation:
        The maximum XOR value is 69 XOR 49 => 116.

Constraints:
    1 <= nums.length <= 10^5
    0 <= nums[i] <= 2^31 - 1

Worked example:
    1. From [3, 5, 8], compare the XOR of 8 with 3 and with 5.
    2. Those XORs are 11 and 13. The largest pair XOR is 13.

Source:
https://takeuforward.org/practice/dsa/maximum-xor-of-two-numbers-in-an-array
"""

# =====================================================
# Solution:
# Approach: Find the best opposite bit at each binary-trie level.
# Pattern: Improving a more significant XOR bit outweighs any lower bits.


class Solution:
    """
    Steps:
    - Initialize Maximum XOR Value: Start from the root node and set the maximum
      XOR value to 0.
    - Return the Result: After processing all bits of all numbers, return the
      maximum XOR value obtained.

    Related: Number of distinct substrings in a string.
    """

    def findMaximumXOR(self, nums):

        # Store the maximum XOR found so far
        max_xor = 0

        # Mask will help isolate prefixes
        mask = 0

        # Iterate from most significant bit to least
        for i in range(31, -1, -1):

            # Update mask to include current bit
            mask |= (1 << i)

            # Store all prefixes of numbers up to current bit
            prefixes = set()

            # Build prefixes using current mask
            for num in nums:
                prefixes.add(num & mask)

            # Assume we can set current bit in max_xor
            candidate = max_xor | (1 << i)

            # Check if two prefixes exist that give candidate
            for prefix in prefixes:

                # If prefix ^ candidate exists in prefixes
                if (prefix ^ candidate) in prefixes:

                    # Update max_xor if valid pair found
                    max_xor = candidate

                    # No need to check further
                    break

        # Return the final maximum XOR
        return max_xor

# TC: O(32N + 32M).
# SC: O(32N).
