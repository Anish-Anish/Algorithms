"""
Aggressive Cows

Given an array nums of size n, which denotes the positions of stalls, and an
integer k, which denotes the number of aggressive cows, assign stalls to k cows
such that the minimum distance between any two cows is the maximum possible.
Find the maximum possible minimum distance.

Example 1:
    Input: n = 6, k = 4, nums = [0, 3, 4, 7, 10, 9]
    Output: 3
    Explanation:
        The maximum possible minimum distance between any two cows will be 3
        when 4 cows are placed at positions [0, 3, 7, 10]. Here the distances
        between cows are 3, 4, and 3 respectively.
        In no manner can we increase the minimum distance beyond 3.

Example 2:
    Input: n = 5, k = 2, nums = [4, 2, 1, 3, 6]
    Output: 5
    Explanation:
        The maximum possible minimum distance between any two cows will be 5
        when 2 cows are placed at positions [1, 6].

Constraints:
    2 <= n <= 10^5
    2 <= k <= n
    0 <= nums[i] <= 10^9
    Stall positions may repeat.

Worked example:
    1. For stalls [1, 2, 4, 8, 9] and three cows, gap 3 allows placements at 1,
       4, and 8.
    2. Gap 4 leaves no legal third stall after 1 and 8, so the best gap is 3.

Source: https://takeuforward.org/practice/dsa/aggressive-cows
"""

# =====================================================
# Linear Search:
# Approach: Sort stalls, then test gaps with greedy placement.
# Pattern: With a short gap range, stop at the first infeasible distance.


class SolutionLinearSearch:
    """
    Steps:
    - Place the first cow in the first stall and each next cow as early as
      possible.
    - Try increasing minimum gaps until you cannot place every cow.

    Related: Minimum days to make M bouquets.
    """

    # Function to check if we can place 'cows'
    # cows with at least 'dist' distance apart
    def canWePlace(self, nums, dist, cows):
        # Size of array
        n = len(nums)

        # Number of cows placed
        cntCows = 1

        # Position of last placed cow
        last = nums[0]
        for i in range(1, n):
            if nums[i] - last >= dist:
                # Place next cow
                cntCows += 1

                # Update the last location
                last = nums[i]
            if cntCows >= cows:
                return True

        return False

    # Function to find the maximum possible minimum
    # distance 'k' cows can have between them in 'nums'
    def aggressiveCows(self, nums, k):
        # Size of array
        n = len(nums)

        # Sort the nums
        nums.sort()

        limit = nums[-1] - nums[0]
        for i in range(1, limit + 1):
            if not self.canWePlace(nums, i, k):
                return i - 1

        # Return the answer
        return limit

# TC: O(n log n + n * stall span).
# SC: O(n) worst-case Python sort space.

# =====================================================
# Binary Search:
# Approach: Sort stalls, then binary-search the largest feasible gap.
# Pattern: If a gap works, all smaller gaps work too.


class Solution:
    """
    Steps:
    - For a trial gap, greedily place each cow in the earliest legal stall.
    - Move right for a feasible gap and left for an infeasible one.

    Related: Minimum days to make M bouquets.
    """

    # Function to check if we can place 'cows'
    # cows with at least 'dist' distance apart
    def canWePlace(self, nums, dist, cows):
        # Size of array
        n = len(nums)

        # Number of cows placed
        cntCows = 1

        # Position of last placed cow
        last = nums[0]
        for i in range(1, n):
            if nums[i] - last >= dist:
                # Place next cow
                cntCows += 1

                # Update the last location
                last = nums[i]
            if cntCows >= cows:
                return True

        return False

    # Function to find the maximum possible minimum
    # distance 'k' cows can have between them in 'nums'
    def aggressiveCows(self, nums, k):
        # Size of array
        n = len(nums)

        # Sort the nums
        nums.sort()

        low = 1
        high = nums[n - 1] - nums[0]
        # Apply binary search
        while low <= high:
            mid = (low + high) // 2
            if self.canWePlace(nums, mid, k):
                low = mid + 1
            else:
                high = mid - 1
        return high

# TC: O(n log n + n log(stall span + 1)).
# SC: O(n) worst-case Python sort space.
