"""
Largest Element

Given an array of integers nums, return the value of the largest element in the
array

Example 1:
    Input: nums = [3, 3, 6, 1]
    Output: 6
    Explanation:
        The largest element in array is 6

Example 2:
    Input: nums = [3, 3, 0, 99, -40]
    Output: 99
    Explanation:
        The largest element in array is 99

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    nums may contain duplicate elements.
"""

# =====================================================
# Brute:
# Approach: Sort in place and read the last element.
# Pattern: Sorted order makes the maximum an endpoint.


class SolutionBrute:
    """
    Steps:
    - Sort the array in ascending order using in-built methods.
    - Return the element at the last index of the array.

    Related: Second Largest Element.
    """

    def largestElement(self, nums):
        # Sort the list
        nums.sort()

        # Largest element will be
        # at the last index of the list
        largest = nums[-1]

        # Return the largest element
        return largest

# TC: O(N * logN), as we are sorting the array, where N is the length of the
#     array.
# SC: O(n) auxiliary space in the worst case for Python's list sort.

# =====================================================
# Optimal:
# Approach: One pass tracking the maximum.
# Pattern: A single extreme needs only the best value seen so far.


class Solution:
    """
    Steps:
    - Create a max variable and initialize it with arr[0], as in the beginning
      the first element should be maximum.
    - Iterate in the array and compare it with other elements to update the
      maximum.
    - If any element is greater than the max value, update max value with the
      element’s value and at last return the max.

    Related: Second Largest Element.
    """

    def largestElement(self, nums):
        # Initialize max_val as the first element
        max_val = nums[0]

        # Traverse the entire list
        for num in nums[1:]:

            # If the current element is greater
            # than max_val, update max_val
            if num > max_val:
                max_val = num

        # Return the largest element found
        return max_val

# TC: O(N) , since there is linear traversal of the array, where N is the length
#     of the array.
# SC: O(1), as only a couple of variables are used.
