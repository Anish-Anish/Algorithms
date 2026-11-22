"""
Search insert position

Given a sorted array of nums consisting of distinct integers and a target value,
return the index if the target is found. If not, return the index where it would
be if it were inserted in order.

Example 1:
    Input: nums = [1, 3, 5, 6], target = 5
    Output: 2
    Explanation:
        The target value 5 is found at index 2 in the sorted array. Hence, the
        function returns 2.

Example 2:
    Input: nums = [1, 3, 5, 6], target = 2
    Output: 1
    Explanation:
        The target value 2 is not found in the array. However, it should be
        inserted at index 1 to maintain the sorted order of the array.

Constraints:
    1 <= nums.length <= 10^5
    -10^5 <= nums[i] <= 10^5
    nums contains distinct values sorted in ascending order.
    -10^5 <= target <= 10^5

Worked example:
    1. Insert 4 into [1, 3, 5]. Value 3 is below 4 and value 5 is at least 4.
    2. The first qualifying value sits at index 2, where 4 would go.

Source: https://takeuforward.org/practice/dsa/search-insert-position
"""

# =====================================================
# Brute:
# Approach: Linear scan for the first value at least the target.
# Pattern: The first value >= target is also its insertion position.


class SolutionBrute:
    """
    Steps:
    - Scan for the first position whose value is at least the target.
    - If none qualifies, the target belongs at the end.

    Related: Lower Bound.
    """

    def searchInsert(self, nums, target):
        # Iterate through the list
        for i in range(len(nums)):
            # If current element is greater than
        # or equal to the target
            if nums[i] >= target:
                # Return the current index
                return i
        # If target is greater than all elements,
        # return the length of the list
        return len(nums)

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Lower-bound binary search.
# Pattern: Insertion position is a sorted boundary, even without an exact hit.


class Solution:
    """
    Steps:
    - Search for the first index where value >= target.
    - Return that boundary, including n when the target belongs at the end.

    Related: Lower Bound.
    """

    def searchInsert(self, nums, target):
        n = len(nums)
        low, high = 0, n - 1
        ans = n

        # Applying Binary Search Algorithm
        while low <= high:
            mid = (low + high) // 2

            # If mid element is greater than
            # or equal to target, update ans
            # and search the left half
            if nums[mid] >= target:
                ans = mid
                high = mid - 1
            else:
                # Otherwise, search the right half
                low = mid + 1

        return ans

# TC: O(log n).
# SC: O(1).
