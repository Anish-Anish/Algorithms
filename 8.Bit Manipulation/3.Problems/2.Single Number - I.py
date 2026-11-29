"""
Single Number - I

Given an array of nums of n integers. Every integer in the array appears twice
except one integer. Find the number that appeared once in the array.

Example 1:
    Input: nums = [1, 2, 2, 4, 3, 1, 4]
    Output: 3
    Explanation: The integer 3 has appeared only once.

Example 2:
    Input: nums = [5]
    Output: 5
    Explanation: The integer 5 has appeared only once.

Constraints:
    1 <= n <= 10^5
    -3*10^5 <= nums[i] <= 3*10^5

Worked example:
    1. For [6, 4, 6, 2, 2], the two copies of 6 cancel under XOR.
    2. The two copies of 2 cancel too, leaving 4.

Source:
https://takeuforward.org/practice/dsa/single-number---i
"""

# =====================================================
# Brute:
# Approach: Frequency counting with a dictionary.
# Pattern: A frequency table works when the answer has a unique count.


class SolutionBrute:
    """
    Steps:
    - Count all values in the dictionary.
    - Return the value whose stored count is one.

    Related: Single Number - II.
    """

    # Function to get the single
    # number in the given array
    def singleNumber(self, nums):

        # Map to store the elements
        # and their frequencies
        mpp = {}

        # Iterate on the array
        for num in nums:
            if num in mpp:
                mpp[num] += 1  #Update the map
            else:
                mpp[num] = 1  #Update the map

        # Iterate on the map
        for key, value in mpp.items():
            # If frequency is 1
            if value == 1:
                # Return the element
                return key

        # Return -1, if there is no
        # number having frequency 1
        return -1

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: XOR all elements to cancel pairs.
# Pattern: Two occurrences of the same integer cancel under XOR.


class Solution:
    """
    Steps:
    - Start with zero and XOR each value into the accumulator.
    - The only unpaired value remains.

    Related: Single Number - II.
    """

    # Function to get the single
    # number in the given array
    def singleNumber(self, nums):
        # Variable to store XOR
        # of all numbers in array
        XOR = 0

        # Iterate on the array to
        # find XOR of all elements
        for num in nums:
            XOR ^= num

        # XOR stores the required answer
        return XOR

# TC: O(N).
# SC: O(1).
