"""
Left Rotate Array by One

Given an integer array nums, rotate the array to the left by one.

Note: There is no need to return anything, just modify the given array.

Example 1:
    Input: nums = [1, 2, 3, 4, 5]
    Output: [2, 3, 4, 5, 1]
    Explanation:
        Initially, nums = [1, 2, 3, 4, 5]
        Rotating once to left -> nums = [2, 3, 4, 5, 1]

Example 2:
    Input: nums = [-1, 0, 3, 6]
    Output: [0, 3, 6, -1]
    Explanation:
        Initially, nums = [-1, 0, 3, 6]
        Rotating once to left -> nums = [0, 3, 6, -1]

Example 3:
    Input: nums = [7, 6, 5, 4]
    Output: [6, 5, 4, 7]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
"""

# =====================================================
# Optimal:
# Approach: Save the first value, shift left, and restore at the end.
# Pattern: A one-step rotation wraps just one value across the ends.


class Solution:
    """
    Steps:
    - Store the value of the first element of the array in a temporary variable.
    - Iterate through the array starting from the second element.
    - Shift each element one position to the left by assigning the current
      element to the position of its predecessor.
    - After completing the iteration, place the value from the temporary
      variable into the last position of the array.

    Related: Left Rotate Array by K Places.
    """

    def rotateArrayByOne(self, nums):
        # Store the first element in a temporary variable
        temp = nums[0]

        # Shift elements to the left
        for i in range(1, len(nums)):
            nums[i - 1] = nums[i]

        # Place the first element at the end
        nums[-1] = temp

# TC: O(N), where N is the number of elements in the array. Each element is
#     visited once during the iteration.
# SC: O(1). The space used does not depend on the size of the input array and
#     remains constant.
