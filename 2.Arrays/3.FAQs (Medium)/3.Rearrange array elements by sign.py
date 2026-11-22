"""
Rearrange array elements by sign

Given an integer array nums of even length consisting of an equal number of
positive and negative integers.Return the answer array in such a way that the
given conditions are met:

Every consecutive pair of integers have opposite signs.
For all integers with the same sign, the order in which they were present in
nums is preserved.
The rearranged array begins with a positive integer.

Example 1:
    Input : nums = [2, 4, 5, -1, -3, -4]
    Output : [2, -1, 4, -3, 5, -4]
    Explanation:
        The positive number 2, 4, 5 maintain their relative positions and -1,
        -3, -4 maintain their relative positions

Example 2:
    Input : nums = [1, -1, -3, -4, 2, 3]
    Output : [1, -1, 2, -3, 3, -4]
    Explanation:
        The positive number 1, 2, 3 maintain their relative positions and -1,
        -3, -4 maintain their relative positions

Constraints:
    2 <= nums.length <= 10^5
    1 <= | nums[i] | <= 10^4
    nums.length is an even number.
    Number of positive and negative numbers are equal.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two sign-based lists, then interleave them.
# Pattern: Separate the groups first when both must keep their own order.


class SolutionBrute:
    """
    Steps:
    - Since the number of positive and negative elements are the same, we put
      positives into an array called “pos” and negatives into an array called
      “neg”.
    - After segregating each of the positive and negative elements, we start
      putting them alternatively back into the original array.
    - Initialize an array which will run from 0 till (sizeOfArray/2 - 1) because
      the number of positive and negative elements are equal, so the total count
      of any of them will be equal to (sizeOfArray/2).
    - Since the array must begin with a positive number and the start index is
      0, so all the positive numbers would be placed at even indices (2*i) and
      negatives at the odd indices (2*i+1), where i is the index of the pos or
      neg array while traversing them simultaneously.

    Related: Sort an array of 0's 1's and 2's.
    """

    # Function to rearrange the given array by signs
    def rearrangeArray(self, nums):
        n = len(nums)

        # Define 2 vectors, one for storing positive
        # and other for negative elements of the array.
        pos = []
        neg = []

        # Segregate the array into positives and negatives.
        for num in nums:
            if num > 0:
                pos.append(num)
            else:
                neg.append(num)

        # Positives on even indices, negatives on odd.
        for i in range(n // 2):
            nums[2 * i] = pos[i]
            nums[2 * i + 1] = neg[i]

        # Return the result
        return nums

# TC: O(N+N/2), where N is the size of the array. O(N) for traversing the array
#     once for segregating positives and negatives and another O(N/2) for adding
#     those elements alternatively to the array.
# SC: O(N/2 + N/2) = O(N), N/2 space required to store each of the positive and
#     negative elements in separate arrays.

# =====================================================
# Optimal:
# Approach: One pass with separate even and odd write indices.
# Pattern: Each sign has predictable slots, so write directly to them.


class Solution:
    """
    Steps:
    - Initialize two variable posIndex as 0 and negIndex as 1 initially.
    - Now, iterate in the array & on encountering the first negative element,
      understand that its first position in resultant array should be starting
      from index 1, as initially positive number will be placed. And then each
      time when a negative number is found, its next position would be 2 steps
      ahead considering that a positive number will occupy space in between 2
      negative numbers. So increment the position of negative number by 2.
    - Similarly, when you encounter the first positive element, it occupies the
      position at index 0 in the resultant array, and then each time on finding
      a positive number, put it on the posIndex and it increments by 2.
    - When both the negIndex and posIndex exceed the size of the array, stop the
      iteration as the whole array is now rearranged alternatively according to
      the sign.

    Related: Sort an array of 0's 1's and 2's.
    """

    # Function to rearrange elements by their sign
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Initialize a result vector of size n
        ans = [0] * n

        # Initialize indices for positive and negative elements
        posIndex, negIndex = 0, 1

        # Traverse through each element in nums
        for i in range(n):
            if nums[i] < 0:

                # If current element is negative,
                # place it at the next odd index in ans
                ans[negIndex] = nums[i]
                # Move to the next odd index
                negIndex += 2

            else:
                ans[posIndex] = nums[i]

                # Move to the next even index
                posIndex += 2

        # Return the rearranged array
        return ans

# TC: O(N), for traversing the array only once where N is the length of the
#     array.
# SC: O(N) to store the resultant array.
