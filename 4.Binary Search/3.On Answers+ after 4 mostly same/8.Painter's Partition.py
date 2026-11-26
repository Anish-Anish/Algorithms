"""
Painter's Partition

You are given A painters and an array C of N integers where C[i] denotes the
length of the ith board. Each painter takes B units of time to paint 1 unit of
board. You must assign boards to painters such that:

Each painter paints only contiguous segments of boards.
No board can be split between painters.
The goal is to minimize the time to paint all boards.

Return the minimum time required to paint all boards modulo 10000003.

Example 1:
    Input: A = 2, B = 5, C = [1, 10]
    Output: 50
    Explanation:
        Painter 1 paints board 0 (length = 1), time = 5
        Painter 2 paints board 1 (length = 10), time = 50
        Max time = 50
        Return 50 % 10000003 = 50

Example 2:
    Input: A = 10, B = 1, C = [1, 8, 11, 3]
    Output: 11
    Explanation:
        Assign each board to a different painter
        Max time = max(1, 8, 11, 3) = 11
        Return 11 % 10000003 = 11

Constraints:
    1 <= A <= 1000
    1 <= B <= 10^6
    1 <= N <= 10^5
    1 <= C[i] <= 10^6

Worked example:
    1. Two painters work on [10, 20, 30, 40], with one time unit per length
       unit.
    2. Cap 59 needs three blocks. Cap 60 fits [10, 20, 30] and [40], so the
       answer is 60.

Source: https://takeuforward.org/practice/dsa/painters-partition
"""

# =====================================================
# Solution:
# Approach: Binary search on board length per painter with greedy grouping.
# Pattern: A larger workload cap cannot require more painters.


class Solution:
    """
    Steps:
    - For a proposed cap, assign each painter a maximal consecutive block of
      boards.
    - Find the smallest feasible cap, then convert length to time and apply the
      modulo.

    Related: Split array - largest sum.
    """

    # Function to check feasibility
    def canPaint(self, C, A, maxLen):
        total, painters = 0, 1
        for length in C:
            if total + length > maxLen:
                painters += 1
                total = length
                if painters > A:
                    return False
            else:
                total += length
        return True

    # Function to find minimum time required
    def paint(self, A, B, C):
        MOD = 10000003
        low, high = max(C), sum(C)
        ans = high

        while low <= high:
            mid = (low + high) // 2
            if self.canPaint(C, A, mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return (ans * B) % MOD

# TC: O(n log(capacity range + 1)).
# SC: O(1).



# ---------------------------
# Problem				What is low?				What is high?
# Painter's Partition		Largest board length			Total board length
# Book Allocation			Largest book's pages			Total pages
# Shipping Capacity			Heaviest package				Total package weight
# Split Array Largest Sum		Largest element				Total array sum

# All four use the same bounds when their array values are positive.