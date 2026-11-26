"""
Capacity to Ship Packages Within D Days

You are given an array weights where weights[i] represents the weight of the
i-th package on a conveyor belt. All the packages must be shipped in the order
given from one port to another within days days.

Each day, the ship can carry a contiguous sequence of packages, as long as the
total weight does not exceed its maximum capacity.

Your task is to find the minimum possible capacity of the ship so that all
packages can be shipped within the given number of days.

Example 1:
    Input: weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5
    Output: 15
    Explanation:
        Minimum ship capacity = 15. One way to ship in 5 days:
        Day 1: 1 + 2 + 3 + 4 + 5 = 15
        Day 2: 6 + 7 = 13
        Day 3: 8
        Day 4: 9
        Day 5: 10
        No day exceeds capacity 15 and all packages are shipped in order in 5
        days.

Example 2:
    Input: weights = [3, 2, 2, 4, 1, 4], days = 3
    Output: 6
    Explanation:
        One possible division with capacity 6:
        Day 1: 3 + 2 = 5
        Day 2: 2 + 4 = 6
        Day 3: 1 + 4 = 5
        All packages shipped in order within 3 days.

Constraints:
    1 <= days <= weights.length <= 5 * 10⁴
    1 <= weights[i] <= 500

Worked example:
    1. Ship [3, 2, 2, 4, 1, 4] within 3 days. Capacity 5 needs 4 days.
    2. Capacity 6 works with [3, 2], [2, 4], and [1, 4], so the answer is 6.

Source:
https://takeuforward.org/practice/dsa/capacity-to-ship-packages-within-d-days
"""

from typing import List

# =====================================================
# Brute Force:
# Approach: Scan capacities and greedily count shipping days.
# Pattern: Try successive capacities when the candidate range is small.


class SolutionBruteForce:
    """
    Steps:
    - Start at the heaviest package and test capacities in increasing order.
    - Pack in order, starting a new day when the next item would exceed
      capacity.

    Related: Book Allocation Problem.
    """

    # Function to find minimum capacity
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # Find minimum capacity as max weight
        left = max(weights)
        # Find maximum capacity as sum of all weights
        right = sum(weights)

        # Brute force: try each capacity
        for cap in range(left, right + 1):
            # Initialize required days and current load
            required_days = 1
            current_load = 0

            # Iterate over each package
            for w in weights:
                # If adding package exceeds capacity
                if current_load + w > cap:
                    # Start a new day
                    required_days += 1
                    current_load = w
                else:
                    # Add to current day's load
                    current_load += w

            # If total days fit allowed days, return capacity
            if required_days <= days:
                return cap

        # Fallback
        return right

# TC: O(n * capacity range).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search on capacity with a greedy day count.
# Pattern: Larger capacities cannot increase the days needed.


class Solution:
    """
    Steps:
    - Use the maximum and total weights as the capacity bounds.
    - For each guess count shipping days, then seek the smallest feasible
      capacity.

    Related: Book Allocation Problem.
    """

    # Check if all packages can be shipped within given days
    def canShip(self, weights: list[int], days: int, capacity: int) -> bool:
        # Initialize required days
        required_days = 1
        # Initialize current load
        curr_load = 0
        # Iterate through all weights
        for w in weights:
            # Start new day if capacity exceeded
            if curr_load + w > capacity:
                required_days += 1
                curr_load = 0
            # Add weight to current load
            curr_load += w
        # Return true if within allowed days
        return required_days <= days

    # Find minimum ship capacity
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        # Lower bound: max weight
        low = max(weights)
        # Upper bound: sum of weights
        high = sum(weights)
        # Initialize answer
        ans = high
        # Binary search
        while low <= high:
            mid = low + (high - low) // 2
            # Check if mid capacity is sufficient
            if self.canShip(weights, days, mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        # Return minimum capacity
        return ans

# TC: O(n log(capacity range + 1)).
# SC: O(1).
