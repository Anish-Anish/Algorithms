"""
Find missing number

Given an integer array of size n containing distinct values in the range from 0
to n (inclusive), return the only number missing from the array within this
range.

Example 1:
    Input: nums = [0, 2, 3, 1, 4]
    Output: 5
    Explanation:
        nums contains 0, 1, 2, 3, 4 thus leaving 5 as the only missing number in
        the range [0, 5]

Example 2:
    Input: nums = [0, 1, 2, 4, 5, 6]
    Output: 3
    Explanation:
        nums contains 0, 1, 2, 4, 5, 6 thus leaving 3 as the only missing number
        in the range [0, 6]

Constraints:
    n == nums.length
    1 <= n <= 10^4
    0 <= nums[i] <= n
    All the numbers of nums are unique.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two nested loops: scan for each expected value.
# Pattern: A known value range lets you test each candidate directly.


class SolutionBrute:
    """
    Steps:
    - Iterate let's say i from 0 to N & for each integer i, try to find it in
      the given array using linear search.
    - To find the number, run another loop and consider a flag variable to
      indicate if the element exists in the array, where flag when set to 1
      means the element is present and flag when set to 0 means the element is
      missing.
    - Initially, the flag value will be set to 0. While iterating the array, if
      we find the element, set the flag to 1 and break out from the loop. Now,
      for any number i, if its not found the flag will remain 0 even after
      iterating the whole array and will return the number.

    Related: Find the repeating and missing number.
    """

    # Function to find the missing number
    def missingNumber(self, nums: List[int]) -> int:
        # Calculate N from the length of nums
        N = len(nums)

        # Outer loop that runs from 0 to N
        for i in range(0, N+1):
            # Flag variable to check
            # if an element exists
            flag = 0

            # Search for the element
            # using linear search
            for num in nums:
                if num == i:
                    # i is present in the array
                    flag = 1
                    break

            # Check if the element
            # is missing (flag == 0)
            if flag == 0:
                return i

        # The following line will never
        # execute, it is just to avoid warnings
        return -1

# TC: O(N^2), where N is the size of the array. In the worst case i.e. if the
#     missing number is N itself, the outer loop will run for N times, and for
#     every single number the inner loop will also run for approximately N
#     times. So, the total time complexity will be O(N^2).
# SC: O(1) , as no extra space is used.

# =====================================================
# Better:
# Approach: Frequency array indexed by value.
# Pattern: A small, dense value range makes direct indexing practical.


class SolutionBetter:
    """
    Steps:
    - The range of the number is 0 to N. So, create hash array of size N+1, as
      we want to store the frequency of N as well.
    - Now, for each element in the given array, store the frequency in the hash
      array.
    - Iterate the array and for each number between 0 to N, check the
      frequencies. And for any number, if the frequency is 0, return it.

    Related: Find the repeating and missing number.
    """

    # Function to find the missing number
    def missingNumber(self, nums: List[int]) -> int:
        N = len(nums)

        # Array to store frequencies, initialized to 0
        freq = [0] * (N + 1)

        # Storing the frequencies in the array
        for num in nums:
            freq[num] += 1

        # Checking the frequencies for numbers 0 to N
        for i in range(0, N + 1):
            if freq[i] == 0:
                return i

        # This line will never execute,
        # it is just to avoid warnings
        return -1

# TC: O(N) + O(N) ~ O(2N), where N is size of the array + 1. For storing the
#     frequencies in the hash array, the program takes O(N) time complexity and
#     for checking the frequencies in the second step again O(N) is required.
#     So, the total time complexity is O(N) + O(N)
# SC: O(N) where N is size of the array + 1, as extra hash space is used.

# =====================================================
# Optimal-I:
# Approach: Arithmetic-series sum minus the actual sum.
# Pattern: One missing value in a full range equals the sum shortfall.


class SolutionOptimalI:
    """
    Steps:
    - Calculate the summation of first N natural numbers(i.e. 1 to N) using the
      formula (N*(N+1))/2 and store in variable sum1
    - Then add all the array elements by iterating in the array and store it in
      variable sum2
    - Finally, consider the difference between the sum1and sum2, return it.

    Related: Find the repeating and missing number.
    """

    # Function to find the missing number
    def missingNumber(self, nums: List[int]) -> int:
        # Calculate N from the length of nums
        N = len(nums)

        # Summation of first N natural numbers
        sum1 = (N * (N + 1)) // 2

        # Summation of all elements in nums
        sum2 = sum(nums)

        # Calculate the missing number
        missingNum = sum1 - sum2

        # Return the missing number
        return missingNum

# TC: O(N) where N is size of array, to compute the sum of the array elements.
# SC: O(1) as no extra space is used.

# =====================================================
# Optimal-II:
# Approach: XOR the expected range with the input.
# Pattern: Matching values cancel under XOR, leaving the missing one.


class Solution:
    """
    Steps:
    - Initialize two variables xor1, xor2 as 0. xor1 variable will calculate the
      XOR of 1 to N
    - Calculate the XOR of all the elements in the array by xor2 = xor2 ^
      arr[i]..
    - Finally, the answer will be the XOR of xor1 and xor2.

    Related: Find the repeating and missing number.
    """

    # Function to find the missing number
    def missingNumber(self, nums: List[int]) -> int:
        xor1 = 0
        xor2 = 0

        # Calculate XOR of all array elements
        for i in range(len(nums)):
            xor1 ^= (i + 1)  # XOR up to [1...N]
            xor2 ^= nums[i]  # XOR of array elements

        # XOR of xor1 and xor2 gives missing number
        return xor1 ^ xor2

# TC: O(N) for getting the sum of the array elements, where N is the size of the
#     array.
# SC: O(1) as no extra space is used.
