"""
Linear Search

Given an array of integers nums and an integer target, find the smallest index
(0 based indexing) where the target appears in the array. If the target is not
found in the array, return -1

Example 1:
    Input: nums = [2, 3, 4, 5, 3], target = 3
    Output: 1
    Explanation:
        The first occurence of 3 in nums is at index 1

Example 2:
    Input: nums = [2, -4, 4, 0, 10], target = 6
    Output: -1
    Explanation:
        The value 6 does not occur in the array, hence output is -1

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    -10^4 <= target <= 10^4
"""

# =====================================================
# Optimal:
# Approach: Linear scan with early return.
# Pattern: An unsorted array and a first-match query call for a scan.


class Solution:
    """
    Steps:
    - Traverse the array from left to right.
    - Return the index as soon as the target matches.
    - Return -1 if the target is absent.

    Related: Search X in sorted array.
    Source: TUF's Linear Search Algorithm article, Python tab.
    """

    def linear_search(self, nums: list[int], target: int) -> int:
        # Check elements from left to right to find the first match.
        for index in range(len(nums)):
            # Return as soon as the target is found.
            if nums[index] == target:
                return index

        # Reaching here means the target is not present.
        return -1

# TC: O(n) worst case.
# SC: O(1) auxiliary space.
