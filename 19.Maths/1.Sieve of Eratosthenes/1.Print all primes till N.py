"""
Print all primes till N

You are given an integer n.

Print all the prime numbers till n (including n).

A prime number is a number that has only two divisor's 1 and the number itself.

Example 1:
    Input: n = 7
    Output: [2, 3, 5, 7]
    Explanation: The number 2 has only two divisors 1 and 2.
        The number 3 has only two divisors 1 and 3.
        The number 5 has only two divisors 1 and 5.
        The number 7 has only two divisors 1 and 7.

Example 2:
    Input: n = 2
    Output: [2]
    Explanation: There is only one number 2 that is a prime till 2.

Constraints:
    2 <= n <= 5*10^5

Worked example:
    1. For N = 10, mark composite multiples of 2 and 3.|The unmarked numbers
       from 2 through 10 are 2, 3, 5, and 7.

Source:
https://takeuforward.org/practice/dsa/print-all-primes-till-n
"""

import math

# =====================================================
# Brute:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBrute:
    """
    Steps:
    - Declare a list to store all the primes till N.
    - Iterate from 2 to N, and check the current value for prime (using the
      optimal way). If found prime, store it in a list.
    - After the iterations are over, all the prime numbers are stored in the
      list.

    Related: Prime factorisation of a Number.
    """

    # Function to find whether
    # the number is prime or not
    def isPrime(self, n):
        # Variable to store the count
        # of divisors of n
        count = 0

        # Loop from 1 to square root of n
        for i in range(1, int(math.sqrt(n)) + 1):
            # Check if i is a divisor
            if n % i == 0:
                # Increment count
                count += 1

                # Check if counterpart divisor is
                # different from original divisor
                if n // i != i:
                    # Increment count
                    count += 1

        # If count is 2, n is prime
        return count == 2

    # Function to get all primes till N
    def primeTillN(self, n):

        # To store all the primes
        primes = []

        # Iterate from 1 to n
        for i in range(2, n + 1):

            # Check if i is prime
            if self.isPrime(i):
                # If found prime, add it to the list
                primes.append(i)

        # Return the list
        return primes

# TC: O(N3/2).
# SC: O(N / logN).

# =====================================================
# Optimal:
# Approach: Mark composites with a sieve or test each candidate separately.
# Pattern: A marked multiple of a known prime cannot be prime itself.


class Solution:
    """
    Steps:
    - Create a list to mark whether numbers up to n are prime, initializing all
      entries as prime.
    - Iterate through numbers starting from 2 up to n.
    - If a number is identified as prime, store it in the result list.

    Related: Prime factorisation of a Number.
    """

    # Function to get all primes till N
    def primeTillN(self, n):

        # To store whether a number is prime or not
        # where all numbers are marked as prime initially
        isPrime = [1] * (n + 1)

        # To store the prime numbers till N
        ans = []

        # Traverse from number 2 till N
        for i in range(2, n + 1):

            # If the number is prime
            if isPrime[i]:
                # Store the number in the result
                ans.append(i)

                # Mark all its multiples as not prime
                for val in range(i * i, n + 1, i):

                    # Marking multiples of i as not prime
                    isPrime[val] = False
        # Return the result
        return ans

# TC: O(N x log(logN)).
# SC: O(N).
