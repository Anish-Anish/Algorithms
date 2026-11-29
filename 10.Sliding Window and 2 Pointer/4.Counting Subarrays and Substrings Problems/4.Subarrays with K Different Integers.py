"""
Subarrays with K Different Integers

You are given an integer array nums and an integer k.

Return the number of good subarrays of nums.

A good subarray is defined as a contiguous subarray of nums that contains
exactly k distinct integers.

A subarray is a contiguous part of the array.

Example 1:
    Input: nums = [1, 2, 1, 2, 3], k = 2
    Output: 7
    Explanation: The 7 subarrays with exactly 2 different integers are:
        [1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2]

Example 2:
    Input: nums = [1, 2, 1, 3, 4], k = 3
    Output: 3
    Explanation: The 3 subarrays with exactly 3 different integers are:
        [1,2,1,3], [2,1,3], [1,3,4]

Constraints:
    1 <= nums.length <= 2 * 10^4
    1 <= nums[i], k <= nums.length

Worked example:
    1. For nums = [1, 2, 1, 3] and k = 2, the valid ranges contain [1, 2], [1,
       2, 1], [2, 1], and [1, 3].
    2. There are 8 subarrays with at most two distinct values and 4 with at most
       one.
    3. Subtract to obtain 4 subarrays with exactly two different integers.

Source:
https://takeuforward.org/practice/dsa/subarrays-with-k-different-integers
"""

# =====================================================
# Solution:
# Approach: Subtract at-most distinct counts using a frequency window.
# Pattern: Exactly k types is the difference between two nested sets of windows.


class Solution:
    """
    Steps:
    - Count valid suffixes with at most k distinct values using two pointers.
    - Repeat for k - 1 and subtract the counts.

    Related: Binary Subarrays With Sum.
    """

    # Helper function to count subarrays with at most k distinct integers
    def atMost(self, nums, k):
        # Dictionary to store frequencies
        freq = {}
        left = result = 0

        # Traverse the array using right pointer
        for right, val in enumerate(nums):
            # Add element to frequency map
            freq[val] = freq.get(val, 0) + 1

            # If new element, reduce allowed distinct count
            if freq[val] == 1:
                k -= 1

            # Shrink the window if distinct > k
            while k < 0:
                freq[nums[left]] -= 1
                if freq[nums[left]] == 0:
                    k += 1
                left += 1

            # Add number of valid subarrays ending at right
            result += right - left + 1

        return result

    # Function to count subarrays with exactly k distinct integers
    def subarraysWithKDistinct(self, nums, k):
        # Exactly k = atMost(k) - atMost(k - 1)
        return self.atMost(nums, k) - self.atMost(nums, k - 1)

# TC: O(n).
# SC: O(d), where d is the number of distinct input values.
