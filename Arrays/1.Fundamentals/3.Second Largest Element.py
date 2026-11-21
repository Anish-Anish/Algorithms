"""
Second Largest Element

Given an array of integers nums, return the second-largest element in the array.
If the second-largest element does not exist, return -1.

Example 1:
    Input: nums = [8, 8, 7, 6, 5]
    Output: 7
    Explanation:
        The largest value in nums is 8, the second largest is 7

Example 2:
    Input: nums = [10, 10, 10, 10, 10]
    Output: -1
    Explanation:
        The only value in nums is 10, so there is no second largest value, thus
        -1 is returned

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    nums may contain duplicate elements.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Sort, then scan backward past the maximum.
# Pattern: Sorting puts duplicates together and ranks distinct values.


class SolutionBrute:
    """
    Steps:
    - Initialize 2 variables largest, and secondLargest. Initialize
      secondLargest to -1 as initially there shall be no second largest element.
    - Sort the array and update largest with last element of array.
    - Now iterate the array from second to last index and if the element is not
      equal to the largest , update secondLargest to that element and break out
      once secondLargest is updated. Return the value stored in secondLargest

    Related: Largest Element.
    """


    # Function to find the second largest element
    def secondLargestElement(self, nums):
        n = len(nums)

        # Check if the array has less than 2 elements
        if n < 2:
            # Indicating no second largest element is possible
            return -1

        # Sort the list in ascending order
        nums.sort()

        # Largest element will be at last index
        largest = nums[-1]

        secondLargest = -1

        # Traverse the sorted list from right to left
        for i in range(n-2, -1, -1):

            # If the current element is not
            # equal to the largest element
            if nums[i] != largest:

                # Assign the current element
                # as the second largest and break
                secondLargest = nums[i]
                break

        # Return the second largest element
        return secondLargest

# TC: O(N * log N) for sorting the array, where N is the length of the array.
# SC: O(log(n)) auxiliary space if we use sort() method.

# =====================================================
# Better:
# Approach: Two scans: find the maximum, then the best distinct value.
# Pattern: Once the maximum is known, exclude it in a second scan.


class SolutionBetter:
    """
    Steps:
    - Initialize two variables largest, and secondLargest to INT_MIN.
    - Iterate the array and find the largest element.
    - In the second iteration check if the element is greater than
      secondLargestand also not equal to largest then update the secondLargest.
      Return secondLargest

    Related: Largest Element.
    """


    def secondLargestElement(self, nums):
        # Get the length of the array
        n = len(nums)

        # Check if the array has less than 2 elements
        if n < 2:
            # If true, return -1 indicating there is no second largest element
            return -1

        # Initialize variables to store the largest and second largest elements
        largest = float('-inf')
        secondLargest = float('-inf')

        # First traversal to find the largest element
        for i in range(n):
            largest = max(largest, nums[i])

        # Second traversal to find second largest element
        for i in range(n):
            if nums[i] > secondLargest and nums[i] != largest:
                secondLargest = nums[i]

        # Return the second largest element
        return -1 if secondLargest == float('-inf') else secondLargest

# TC: O(N) + O(N) = O(2N), due to two linear traversals, where N is the length
#     of the array.
# SC: O(1), as no additional space is required.

# =====================================================
# Optimal:
# Approach: One pass tracking the two largest distinct values.
# Pattern: A fixed top-two query only needs two running candidates.


class Solution:
    """
    Steps:
    - Initialize two variables: largest, and secondLargest. Initialize largest
      and secondLargest to INT_MIN as initially none of them should be holding
      any values.
    - If the current element is larger than largest, update secondLargest and
      largest.
    - Else if the current element is larger than secondLargest and not equal to
      largest, update secondLargest.
    - Traverse the entire array to update the second largest element in declared
      variable i.e, secondLargest.

    Related: Largest Element.
    """

    def secondLargestElement(self, nums: List[int]) -> int:

        if len(nums) < 2:
            return -1

        largest =  float('-inf')
        second_largest =  float('-inf')

        for num in nums:

            if num > largest:
                second_largest = largest
                largest = num

            elif num > second_largest and num != largest:
                second_largest = num

        return -1 if second_largest == float('-inf') else second_largest

# TC: O(N), because the solution involves a single traversal, where N is the
#     length of the array,
# SC: O(1) as no additional space is required.
