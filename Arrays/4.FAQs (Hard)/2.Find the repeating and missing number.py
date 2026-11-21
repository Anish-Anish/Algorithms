"""
Find the repeating and missing number

Given an integer array nums of size n containing values from [1, n] and each
value appears exactly once in the array, except for A, which appears twice and B
which is missing.

Return the values A and B, as an array of size 2, where A appears in the 0-th
index and B in the 1st index.

Note: You are not allowed to modify the original array.

Example 1:
    Input: nums = [3, 5, 4, 1, 1]
    Output: [1, 2]
    Explanation:
        1 appears two times in the array and 2 is missing from nums

Example 2:
    Input: nums = [1, 2, 3, 6, 7, 5, 7]
    Output: [7, 4]
    Explanation:
        7 appears two times in the array and 4 is missing from nums.

Constraints:
    n == nums.length
    1 <= n <= 10^5
    n - 2 elements in nums appear exactly once and are valued between [1, n].
    1 element in nums appears twice, and is valued between [1, n].
"""

# =====================================================
# Brute:
# Approach: Two nested loops to count each expected value.
# Pattern: In a known range, zero and two occurrences identify the answers.


class SolutionBrute:
    """
    Steps:
    - Iterate in array from 1 to N & for each integer, i, count its occurrence
      in the given array using linear search.
    - Store those two elements that have the occurrence of 2 and 0. Finally,
      return the elements.

    Related: Find missing number.
    """

    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):

        # Size of the array
        n = len(nums)
        repeating, missing = -1, -1

        # Find the repeating and missing number:
        for i in range(1, n + 1):

            # Count the occurrences:
            cnt = 0

            for j in range(n):
                if nums[j] == i:
                    cnt += 1

            # Check if i is repeating or missing
            if cnt == 2:
                repeating = i
            elif cnt == 0:
                missing = i

            # If both repeating and missing
            # are found, break out of loop
            if repeating != -1 and missing != -1:
                break

        # Return [repeating, missing]
        return [repeating, missing]

# TC: O(N2), where N is the size of the array. Since we are using nested loops
#     to count occurrences of every element between 1 to N.
# SC: O(1) as no extra space is used.

# =====================================================
# Better:
# Approach: Frequency array indexed by value.
# Pattern: Use a dense value range as indices, then find counts 0 and 2.


class SolutionBetter:
    """
    Steps:
    - The range of the number is 1 to N, so declare a hash array of size N+1 (as
      we want to store the frequency of N as well).
    - Iterate all the elements of the given array and update the hash array when
      an element is encountered .
    - Now, iterate in the hash array and return the two elements with
      frequencies 2 and 0.

    Related: Find missing number.
    """

    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):

        # Size of the array
        n = len(nums)

        # Hash array to count occurrences
        hash = [0] * (n + 1)

        # Update the hash array:
        for num in nums:
            hash[num] += 1

        repeating = -1
        missing = -1

        # Find the repeating and missing number:
        for i in range(1, n + 1):
            if hash[i] == 2:
                repeating = i
            elif hash[i] == 0:
                missing = i

            # If both repeating and missing
            # are found, break out of loop
            if repeating != -1 and missing != -1:
                break

        # Return [repeating, missing]
        return [repeating, missing]

# TC: O(2*N), for using two loops each running for N times, where N is the size
#     of the array.
# SC: O(N) for using a hash array.

# =====================================================
# Optimal-I:
# Approach: Expected sums and sums of squares to solve equations.
# Pattern: Two missing pieces of information need two independent totals.


class SolutionOptimalI:
    """
    Steps:
    - First, find out the values of S and Sn, where S is the sum of all the
      elements of the array and Sn is the sum of natural numbers from 1 to N.
      Then calculate S - Sn and S - Sn = X - Y, where X is repeating number and
      Y is the missing number.
    - Next, find the values of S2 and S2n , where S2 is the summation of squares
      of all the elements in the given array and S2n is summation of squares of
      the first N numbers((N*(N+1)*(2N+1))/6). Then calculate S2 - S2n and S2 -
      S2n = X2 - Y2.
    - From the above steps X+Y = (S2 - S2n) / (X-Y)
    - After performing steps 1 and 2, we will be having the values of X + Y and
      X - Y. Now, by substitution of values, we can easily find the values of X
      and Y. Finally, return X and Y.

    Related: Find missing number.
    """

    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):

        # Size of the array
        n = len(nums)

        # Sum of first n natural numbers
        SN = (n * (n + 1)) // 2

        # Sum of squares of first n natural numbers
        S2N = (n * (n + 1) * (2 * n + 1)) // 6

        # Calculate actual sum (S) and sum
        # of squares (S2) of array elements
        S = 0
        S2 = 0
        for num in nums:
            S += num
            S2 += num * num

        # Compute the difference values
        val1 = S - SN

        # S2 - S2n = X^2 - Y^2
        val2 = S2 - S2N

        # Calculate X + Y using X + Y = (X^2 - Y^2) / (X - Y)
        val2 = val2 // val1

        # Calculate X and Y from X + Y and X - Y
        # X = ((X + Y) + (X - Y)) / 2
        # Y = X - (X - Y)
        x = (val1 + val2) // 2
        y = x - val1

        # Return the results as [repeating, missing]
        return [int(x), int(y)]

# TC: O(N), as a single loop is used, where N is the size of the given array.
# SC: O(1) no extra space is used.

# =====================================================
# Optimal-II:
# Approach: XOR cancellation + split by a differing bit + count check.
# Pattern: Split the two unmatched values by a bit where they differ.


class Solution:
    """
    Steps:
    - For the first step, iterate and calculate the XOR of all the array
      elements and the numbers between 1 to N. Let’s call this value xr.
    - In order to find the position of the first set bit from the right, either
      use a loop or perform AND of the xr and negation of (xr-1) i.e. (xr &
      ~(xr-1)).
    - Now, take two variables i.e. zero and one & check the bit of that position
      for every element (array elements as well as numbers between 1 to N). If
      the bit is 1: We will XOR that element with variable one. If the bit is 0,
      XOR that element with variable zero.
    - Finally, we have two variables i.e. two numbers zero and one. Among them,
      one is repeating and the other is missing. It’s time to identify them.
    - Traverse the entire array and check how many times variable zero appears.
      If it appears twice, it will be the repeating number, otherwise, it will
      be the missing. Now, based on variable zero’s identity, determine in which
      category, variable one belongs.

    Related: Find missing number.
    """

    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):

        # size of the array
        n = len(nums)

        xr = 0

        for i in range(n):
            # XOR of all elements in nums
            xr = xr ^ nums[i]

            # XOR of numbers from 1 to n
            xr = xr ^ (i + 1)

        # Get the rightmost set bit in xr
        number = (xr & ~(xr - 1))

        # Group the numbers based on the differentiating bit
        # Number that falls into the 0 group
        zero = 0

        # Number that falls into the 1 group
        one = 0

        for i in range(n):
            # Check if nums[i] belongs to the 1 group
            # based on the differentiating bit
            if (nums[i] & number) != 0:

                # XOR operation to find numbers in the 1 group
                one = one ^ nums[i]

            else:
                # XOR operation to find numbers in the 0 group
                zero = zero ^ nums[i]

        # Group numbers from 1 to n based on differentiating bit
        for i in range(1, n + 1):

            # Check if i belongs to the 1 group
            # based on the differentiating bit
            if (i & number) != 0:
                # XOR operation to find numbers in the 1 group
                one = one ^ i

            else:
                # XOR operation to find numbers in the 0 group
                zero = zero ^ i

        # Count occurrences of zero in nums
        cnt = 0

        for i in range(n):
            if nums[i] == zero:
                cnt += 1

        if cnt == 2:
            # zero is the repeating number,
            # one is the missing number
            return [zero, one]

        # one is the repeating number,
        # zero is the missing number
        return [one, zero]

# TC: O(N), using only one loop running for N times, where N is the size of the
#     given array.
# SC: O(1) no extra space is used.
