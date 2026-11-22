"""
Find square root of a number

Given a positive integer n. Find and return its square root. If n is not a
perfect square, then return the floor value of sqrt(n).

Example 1:
    Input: n = 36
    Output: 6
    Explanation:
        6 is the square root of 36.

Example 2:
    Input: n = 28
    Output: 5
    Explanation:
        The square root of 28 is approximately 5.292. So, the floor value will
        be 5.

Constraints:
    0 <= n <= 2^31 - 1

Worked example:
    1. For n = 26, 5 squared is 25 and still fits.
    2. 6 squared is 36 and is too large, so the floor root is 5.

Source: https://takeuforward.org/practice/dsa/find-square-root-of-a-number
"""

# =====================================================
# Linear Search:
# Approach: Try integer squares in increasing order.
# Pattern: Stop at the first square above n; the previous root is the floor.


class SolutionLinearSearch:
    """
    Steps:
    - Try successive integers while their squares fit under n.
    - Keep the largest integer whose square is at most n.

    Related: Find Nth root of a number.
    """

    # Function to compute the floor of square root
    # of a given integer
    def floorSqrt(self, n: int) -> int:
        ans = 0

        # Linear search in the answer space
        for i in range(1, n + 1):
            val = i * i
            # Check if val is less than or equal to n
            if val <= n:
                ans = i  # Update ans to current value of i
            else:
                break  # Exit loop if val exceeds n

        # Return the computed floor of square root
        return ans

# TC: O(sqrt(n)).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Binary search for the largest integer whose square fits.
# Pattern: The predicate mid squared <= n changes from true to false.


class Solution:
    """
    Steps:
    - Compare the candidate's square with n.
    - Move right if it fits, or left if oversize. Return the last feasible
      integer.

    Related: Find Nth root of a number.
    """

    # Function to compute the floor of
    # square root of a given integer
    def floorSqrt(self, n: int) -> int:
        low, high = 1, n

        # Binary search on the answer space
        while low <= high:
            mid = low + (high - low) // 2
            val = mid * mid  # Python ints are unbounded

            # Check if val is less than or equal to n
            if val <= n:
                # Move to the right part
                low = mid + 1
            else:
                # Move to the left part
                high = mid - 1

        # Return the floor of square root
        return high

# TC: O(log(n + 1)).
# SC: O(1).
