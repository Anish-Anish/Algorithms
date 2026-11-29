"""
Single Number - II

Given an array nums where each integer in nums appears thrice except one. Find
out the number that has appeared only once.

Example 1:
    Input: nums = [2, 2, 2, 3]
    Output: 3
    Explanation: The integers 3 has appeared only once.

Example 2:
    Input: nums = [1, 0, 3, 0, 1, 1, 3, 3, 10, 0]
    Output: 10
    Explanation: The integers 10 has appeared only once.

Constraints:
    1 <= n <= 3*10^4
    -2^31 <= nums[i] <= 2^31 - 1

Worked example:
    1. For [2, 2, 2, 5], the three copies of 2 contribute three ones to bit 1.
    2. That count becomes zero modulo 3. Bits 2 and 0 each have one, giving 101
       (5).

Source:
https://takeuforward.org/practice/dsa/single-number---ii
"""

# =====================================================
# Brute:
# Approach: Frequency counting with a dictionary.
# Pattern: Count exact occurrences when most values appear three times.


class SolutionBrute:
    """
    Steps:
    - Build a dictionary of value frequencies.
    - Return the entry whose count is one.

    Related: Single Number - I.
    """

    # Function to get the single
    # number in the given array
    def singleNumber(self, nums):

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
                # Return the element
                return key

        # Return -1, if there is no
        # number having frequency 1
        return -1

# TC: O(N).
# SC: O(N).

# =====================================================
# Better I:
# Approach: Use a bit count modulo three at each of 32 positions.
# Pattern: Tripled values contribute a multiple of three to each bit column.


class SolutionBetterI:
    """
    Steps:
    - Count ones at each bit position and keep any nonzero remainder modulo
      three.
    - Convert the reconstructed 32-bit result back to a signed integer.

    Related: Single Number - I.
    """

    # Function to get the single
    # number in the given array
    def singleNumber(self, nums):
        # Variable to store the ans
        ans = 0

        # Checking every bit position
        for bitIndex in range(32):

            # Variable to count number of
            # set bits in bitIndex position
            count = 0

            # Traversing all elements
            for num in nums:

                # Counting elements having set
                # bits at bitIndex position
                if num & (1 << bitIndex):
                    count += 1

            # Updating bits in answer
            if count % 3 != 0:
                ans |= (1 << bitIndex)

        # Handling negative numbers
        if ans >= 2**31:  # If the sign bit is set
            ans -= 2**32

        return ans

# TC: O(32*N).
# SC: O(1).

# =====================================================
# Better II:
# Approach: Sort and inspect runs of three.
# Pattern: Sorting puts all three copies of each repeated value together.


class SolutionBetterII:
    """
    Steps:
    - Sort the array and compare successive bucket starts with their next
      element.
    - Return the unmatched element, or the last value if every bucket matches.

    Related: Single Number - I.
    """

    # Function to get the single
    # number in the given array
    def singleNumber(self, nums):
        # Variable to store size of array
        n = len(nums)

        # Sorting the array
        nums.sort()

        # Traversing the array
        for i in range(1, len(nums), 3):
            # Checking the elements
            # in the bucket
            if nums[i] != nums[i - 1]:
                # Return the single number
                return nums[i - 1]

        # If not found till now, then
        # the last number will be single
        return nums[n - 1]

# TC: O(Nlog(N)).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Track bit counts modulo three in two masks.
# Pattern: Two masks can encode each bit's count cycling through 0, 1, and 2.


class Solution:
    """
    Steps:
    - Update the ones and twos masks for each value.
    - Clear a bit from both masks on its third occurrence and return ones.

    Related: Single Number - I.
    """

    def singleNumber(self, nums):
        # Two buckets
        ones, twos = 0, 0

        # Traverse the array
        for num in nums:
            # Add the number to Ones, if it is not in Twos
            ones = (ones ^ num) & ~twos

            # Add the number to Twos, if it is already in Ones
            twos = (twos ^ num) & ~ones

        return ones

# TC: O(N).
# SC: O(1).
