"""
Single Number - III

Given an array nums of length n, every integer in the array appears twice except
for two integers. Identify and return the two integers that appear only once in
the array. Return the two numbers in ascending order.

For example, if nums = [1, 2, 1, 3, 5, 2], the correct answer is [3, 5], not [5,
3].

Example 1:
    Input: nums = [1, 2, 1, 3, 5, 2]
    Output: [3, 5]
    Explanation: The integers 3 and 5 have appeared only once.

Example 2:
    Input: nums = [-1, 0]
    Output: [-1, 0]
    Explanation: The integers -1 and 0 have appeared only once.

Constraints:
    2 <= nums.length <= 10^5
    -3*10^5 <= nums[i] <= 3*10^5
    Every integer in nums appears twice except two integers.

Worked example:
    1. For [6, 4, 6, 3], the total XOR is 4 XOR 3 = 7 (111).
    2. Split by bit 0. The even group [6, 4, 6] leaves 4 and the odd group [3]
       leaves 3.
    3. Return the two values in ascending order as [3, 4].

Source:
https://takeuforward.org/practice/dsa/single-number---iii
"""

# =====================================================
# Brute:
# Approach: Frequency counting followed by sorting the results.
# Pattern: A map can identify both answers by their frequency of one.


class SolutionBrute:
    """
    Steps:
    - Count each value.
    - Collect the two values with count one and sort them.

    Related: Single Number - I.
    """

    # Function to get the single
    # number in the given array
    def singleNumber(self, nums):

        # Array to store the answer
        ans = []

        # Map to store the elements
        # and their frequencies
        mpp = {}

        # Iterate on the array
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1 # Update the map

        # Iterate on the map
        for key, value in mpp.items():
            # If frequency is 1
            if value == 1:
                # Add the element to
                # the result array
                ans.append(key)

        # Return the result after sorting
        ans.sort()
        return ans

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: XOR the array, then split by one differing bit.
# Pattern: A bit set in the XOR of the two answers is set in only one of them.


class Solution:
    """
    Steps:
    - Cancel all pairs with XOR and isolate the lowest set bit of the result.
    - Split by that bit, XOR each group, and return the two results in order.

    Related: Single Number - I.
    """

    # Function to get the single
    # numbers in the given array
    def singleNumber(self, nums):
        # Variable to store size of array
        n = len(nums)

        # Variable to store XOR of all elements
        XOR = 0

        # Traverse the array
        for i in range(n):
            # Update the XOR
            XOR = XOR ^ nums[i]

        # Variable to get the rightmost
        # set bit in overall XOR
        rightmost = (XOR & (XOR - 1)) ^ XOR

        # Variables to stores XOR of
        # elements in bucket 1 and 2
        XOR1, XOR2 = 0, 0

        # Traverse the array
        for i in range(n):
            # Divide the numbers among bucket 1
            # and 2 based on rightmost set bit
            if nums[i] & rightmost:
                XOR1 = XOR1 ^ nums[i]
            else:
                XOR2 = XOR2 ^ nums[i]

        # Return the result in sorted order
        return [XOR1, XOR2] if XOR1 < XOR2 else [XOR2, XOR1]

# TC: O(N).
# SC: O(1).
