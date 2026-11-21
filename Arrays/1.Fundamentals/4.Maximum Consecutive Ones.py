"""
Maximum Consecutive Ones

Given a binary array nums, return the maximum number of consecutive 1s in the
array.

A binary array is an array that contains only 0s and 1s.

Example 1:
    Input: nums = [1, 1, 0, 0, 1, 1, 1, 0]
    Output: 3
    Explanation:
        The maximum consecutive 1s are present from index 4 to index 6,
        amounting to 3 1s

Example 2:
    Input: nums = [0, 0, 0, 0, 0, 0, 0, 0]
    Output: 0
    Explanation:
        No 1s are present in nums, thus we return 0

Example 3:
    Input: nums = [1, 0, 1, 1, 1, 0, 1, 1, 1]
    Output: 3

Constraints:
    1 <= nums.length <= 10^5
    nums[i] is either 0 or 1.
"""

from typing import List

# =====================================================
# Optimal:
# Approach: One pass with current and longest run counters.
# Pattern: A zero breaks a run, so reset the current length there.


class Solution:
    """
    Steps:
    - Initialize two variables, count and max_count to 0. Traverse the array and
      if the current element is 1, increment the count by 1.
    - Update max_count if count is greater than max_count.
    - If the current element is 0, reset the count variable to 0 and at last
      return max_count.

    Related: Max Consecutive Ones II.
    """

    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Initialize count and max_count
        # to track current and maximum consecutive 1s
        cnt = 0
        maxi = 0

        # Traverse the array
        for num in nums:
            # If the current element is 1, increment the count
            if num == 1:
                cnt += 1

                # Update maxi if current count is greater than maxi
                maxi = max(maxi, cnt)

            else:
                # If the current element is 0, reset the count
                cnt = 0

        # Return the maximum count of consecutive 1s
        return maxi

# TC: O(N), as there is single traversal of the array .Here N is the number of
#     elements in the array.
# SC: O(1), as no additional space is used .
