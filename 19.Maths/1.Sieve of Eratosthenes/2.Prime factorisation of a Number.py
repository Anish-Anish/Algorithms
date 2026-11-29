"""
Prime factorisation of a Number

You are given an integer array queries of length n.

Return the prime factorization of each number in array queries in sorted order.

Example 1:
    Input: queries = [2, 3, 4, 5, 6]
    Output: [ [2], [3], [2, 2], [5], [2, 3] ]
    Explanation: The values 2, 3, 5 are itself prime numbers.
        The prime factorization of 4 will be --> 2 * 2.
        The prime factorization of 6 will be --> 2 * 3.

Example 2:
    Input: queries = [7, 12, 18]
    Output: [ [7], [2, 2, 3], [2, 3, 3] ]
    Explanation: The value 7 itself is a prime number.
        The prime factorization of 12 will be --> 2 * 2 * 3.
        The prime factorization of 18 will be --> 2 * 3 * 3.

Constraints:
    1 <= n <= 10^5
    2 <= queries[i] <= 2*10^5

Worked example:
    1. Divide 12 by 2 twice, leaving 3.
    2. Then divide by 3. Its sorted factorization is [2, 2, 3].

Source:
https://takeuforward.org/practice/dsa/prime-factorisation-of-a-number
"""

import math

MAX_N = 200000

SPF = [1] * (MAX_N + 1)

# =====================================================
# Brute:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBrute:
    """
    Steps:
    - Prime Factorization of a Single Number.
    - A helper function is created to find the prime factors of a single number.
      It starts by repeatedly dividing the number by 2 to handle all factors of
      2.
    - Then, it iterates through all odd numbers from 3 up to the square root of
      the number, dividing the number by these odd numbers to find and store
      their factors.

    Related: Print all primes till N.
    """

    # Helper function to find the prime
    # factorization of a number
    def primeFact(self, n):
        # To store the result
        ans = []

        # Keep dividing the number
        # with 2 till it is possible
        while n % 2 == 0:
            # Add 2 to result
            ans.append(2)

            # Update the number
            n = n // 2

        # Start iterating from 3 skipping
        # one number (because n is now odd)
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            # While i divides n
            while n % i == 0:
                # Store the number
                ans.append(i)

                # Update the number
                n = n // i

        # Edge case
        if n > 2:
            ans.append(n)

        # Return the result
        return ans

    # Function to get the prime
    # factorization of all the number
    def primeFactors(self, queries):
        # To store the answer
        ans = []

        # Iterate on each number in query
        for i in range(len(queries)):
            # Function call to get the prime
            # factorization of current number
            ans.append(self.primeFact(queries[i]))

        # Return the answer
        return ans

# TC: O(N x num1/2).
# SC: O(N x log2(num)).

# =====================================================
# Optimal:
# Approach: Divide out prime factors until the number is exhausted.
# Pattern: Repeating a division records repeated prime factors.


class Solution:
    """
    Steps:
    - An array, SPF, is initialized where each index represents a number, and
      the value at that index represents the smallest prime factor of the
      number. Initially, all values are set to 1.
    - Iterate through all numbers from 2 to MAX_N (200000 in this case).
    - For each prime number found (i.e., numbers whose SPF value is still 1),
      mark its multiples with the prime number as their smallest prime factor.

    Related: Print all primes till N.
    """

    def __init__(self):
        self.sieve()

    # Function to precompute smallest prime
    # factor using sieve of eratosthenes
    def sieve(self):
        # Iterate on all the number
        for i in range(2, MAX_N + 1):
            # If the number is a prime number
            if SPF[i] == 1:
                # Mark all its multiples who have not
                # received their smallest prime factor yet
                for j in range(i, MAX_N + 1, i):

                    # If smallest prime factor not received yet
                    if SPF[j] == 1:
                        # Store i as the smallest
                        # prime factor for its multiple
                        SPF[j] = i

    # Helper function to find the prime
    # factorization of a number
    def primeFact(self, n):
        # To store the result
        ans = []

        # Until the number is not reduced to 1
        while n != 1:
            # Add the smallest prime factor to the list
            ans.append(SPF[n])
            # Update the number
            n = n // SPF[n]

        # Return the result
        return ans

    # Function to get the prime
    # factorization of all the number
    def primeFactors(self, queries):
        # To store the answer
        ans = []

        # Iterate on each number in query
        for query in queries:
            # Function call to get the prime
            # factorization of current number
            ans.append(self.primeFact(query))

        # Return the answer
        return ans

# TC: O(max_N x log(log(max_N))).
# SC: O(max_N).
