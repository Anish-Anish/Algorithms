"""
Count primes in range L to R

You are given an 2D array queries of dimension n*2.

The queries[i] represents a range from queries[i][0] to queries[i][1] (include
the end points).

Return the count of prime numbers present in between each range in queries
array.

Example 1:
    Input: queries = [ [2, 5], [4, 7] ]
    Output: [3, 2]
    Explanation: The range 2 to 5 contains three prime numbers 2, 3, 5.
        The range 4 to 7 contains two prime numbers 5, 7.

Example 2:
    Input: queries = [ [1, 7], [3, 7] ]
    Output: [4, 3]
    Explanation: The range 1 to 7 contains four prime numbers 2, 3, 5, 7.
        The range 3 to 7 contains three prime numbers 3, 5, 7.

Constraints:
    1 <= n <= 10^5
    1 <= queries[i][0] <= queries[i][1] <= 10^5

Worked example:
    1. For [4, 11], the primes in range are 5, 7, and 11.
    2. Count primes through 11 and subtract the count through 3 to get 3.

Source:
https://takeuforward.org/practice/dsa/count-primes-in-range-l-to-r
"""

# =====================================================
# Brute:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBrute:
    """
    Steps:
    - The following approach, based on the provided code snippet, outlines an
      effective solution.
    - Define a function that accepts a list of queries, where each query is a
      pair of integers (L, R).
    - Determine the number of queries (Q) from the size of the list.

    Related: Prime factorisation of a Number.
    """

    def primesInRange(self, queries):
        # List to store the results of each query
        result = []

        for l, r in queries:
            # Counter for the number of prime numbers
            count = 0

            for j in range(l, r + 1):
                # Check if the number is prime
                if self.isPrime(j):
                    count += 1
                    # Store the result for the current query
            result.append(count)

        return result

    def isPrime(self, n):
        if n <= 1:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

# SC: O(1).

# =====================================================
# Optimal:
# Approach: Count primes in each query with a sieve and prefix counts.
# Pattern: A prefix-count difference answers each inclusive range.


class Solution:
    """
    Steps:
    - Identify the maximum value present in all the queries to determine the
      upper limit for prime number computation.
    - Use the Sieve of Eratosthenes to precompute all prime numbers up to the
      identified maximum value.
    - Create a prefix sum array where each index stores the cumulative count of
      prime numbers from the start up to that index.

    Related: Prime factorisation of a Number.
    """

    def primesInRange(self, queries):
        if not queries:
            return []

        # Find the maximum value in the queries
        # to determine the sieve range
        max_val = max(max(q) for q in queries)

        # Step 1: Use the Sieve of Eratosthenes
        # to find all primes up to max_val
        is_prime = [True] * (max_val + 1)
        # 0 and 1 are not primes
        is_prime[0] = is_prime[1] = False

        p = 2
        while p * p <= max_val:
            if is_prime[p]:
                for i in range(p * p, max_val + 1, p):
                    is_prime[i] = False
            p += 1

        # Step 2: Create a prefix sum array
        # to count primes up to each number
        prime_count = [0] * (max_val + 1)
        for i in range(1, max_val + 1):
            prime_count[i] = prime_count[i - 1]
            if is_prime[i]:
                prime_count[i] += 1

        # Step 3: Process each query to find the
        # number of primes in the given range
        result = []
        for q in queries:
            start, end = q
            if start == 0:
                result.append(prime_count[end])
            else:
                result.append(prime_count[end] - prime_count[start - 1])

        return result

# TC: O(N log (log N)).
# SC: O(N).
