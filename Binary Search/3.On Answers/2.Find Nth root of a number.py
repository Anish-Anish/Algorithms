"""
Find Nth root of a number

Given two numbers N and M, find the Nth root of M. The Nth root of a number M is
defined as a number X such that when X is raised to the power of N, it equals M.
If the Nth root is not an integer, return -1.

Example 1:
    Input: N = 3, M = 27
    Output: 3
    Explanation:
        The cube root of 27 is equal to 3.

Example 2:
    Input: N = 4, M = 69
    Output: -1
    Explanation:
        The 4th root of 69 does not exist. So, the answer is -1.

Constraints:
    1 <= N <= 30
    1 <= M <= 10^9

Worked example:
    1. For N = 3 and M = 27, candidate 2 gives 8, which is too small.
    2. Candidate 3 gives exactly 27, so the returned root is 3.

Source: https://takeuforward.org/practice/dsa/find-nth-root-of-a-number
"""

# =====================================================
# Linear Search:
# Approach: Candidate scan with exponentiation by squaring.
# Pattern: Powers grow with the base, so stop at the first overshoot.


class SolutionLinearSearch:
    """
    Steps:
    - Try bases from one upward, computing each Nth power by squaring.
    - Return the exact base or -1 if a power exceeds M first.

    Related: Find square root of a number.
    """

    # Function to calculate power using
    # exponentiation by squaring method
    def Pow(self, b, exp):
        ans = 1
        base = b

        # Exponentiation by squaring method
        while exp > 0:
            if exp % 2 == 1:
                exp -= 1
                ans *= base
            else:
                exp //= 2
                base *= base
        return ans

    # Function to find the nth root
    # root of m using linear search
    def NthRoot(self, N: int, M: int) -> int:
        # Linear search on the answer space
        for i in range(1, M + 1):
            val = self.Pow(i, N)

            # Check if the computed
            # value is equal to M
            if val == M:
                # Return the root value
                return i
            elif val > M:
                break
        # Return -1 if no root found
        return -1

# TC: O(M^(1/N) log(N + 1)) arithmetic steps.
# SC: O(1) variables.

# =====================================================
# Binary Search:
# Approach: Binary search on the base with capped power checks.
# Pattern: Positive integer powers grow monotonically with their base.


class Solution:
    """
    Steps:
    - Compare the midpoint raised to N with M, stopping multiplication if too
      large.
    - Search higher or lower bases based on that comparison.

    Related: Find square root of a number.
    """

    # Helper function to check mid^N compared to M
    def helperFunc(self, mid, n, m):
        ans, base = 1, mid

        while n > 0:
            if n % 2 == 1:
                ans *= base
                if ans > m:
                    return 2  # Early exit
                n -= 1
            else:
                n //= 2
                base *= base
                if base > m:
                    return 2

        if ans == m:
            return 1
        return 0

    # Function to find the Nth root of M using Binary Search
    def NthRoot(self, N, M):
        low, high = 1, M

        while low <= high:
            mid = (low + high) // 2
            midN = self.helperFunc(mid, N, M)

            if midN == 1:
                return mid  # Found exact root
            elif midN == 0:
                low = mid + 1  # Move right
            else:
                high = mid - 1  # Move left

        return -1  # No integer root found

# TC: O(log(M + 1) log(N + 1)) arithmetic steps.
# SC: O(1) variables.
