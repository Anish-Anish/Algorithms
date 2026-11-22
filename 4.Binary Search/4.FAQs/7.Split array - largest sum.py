"""
Split array - largest sum

Given an integer array a of size n and an integer k. Split the array a into k
non-empty subarrays such that the largest sum of any subarray is minimized.
Return the minimized largest sum of the split.

Example 1:
    Input: a = [1, 2, 3, 4, 5], k = 3
    Output: 6
    Explanation:
        There are many ways to split the array a[] into k consecutive subarrays.
        The best way to do this is to split the array a[] into [1, 2, 3], [4],
        and [5], where the largest sum among the three subarrays is only 6.

Example 2:
    Input: a = [3,5,1], k = 3
    Output: 5
    Explanation:
        There is only one way to split the array a[] into 3 subarrays, i.e.,
        [3], [5], and [1]. The largest sum among these subarrays is 5.

Constraints:
    1 ≤ n ≤ 10^4
    1 ≤ k ≤ n
    1 ≤ a[i] ≤ 10^4

Worked example:
    1. For [7, 2, 5, 10, 8] and k = 2, cap 17 forces three groups.
    2. Cap 18 fits [7, 2, 5] and [10, 8]. The smallest feasible cap is 18.

Source: https://takeuforward.org/practice/dsa/split-array---largest-sum
"""

# =====================================================
# Solution:
# Approach: Binary search on largest segment sum with greedy splits.
# Pattern: Increasing the sum cap cannot require more nonnegative segments.


class Solution:
    """
    Steps:
    - For a proposed largest sum, extend each segment until the next value would
      exceed it.
    - Seek the smallest cap allowing at most k segments.

    Related: Painter's Partition.
    """

    # Function to count partitions such
    # that each partition has sum <= maxSum
    def countPartitions(self, a, maxSum):
        n = len(a)
        partitions = 1
        subarraySum = 0

        for i in range(n):
            if subarraySum + a[i] <= maxSum:
                # Add element to the current subarray
                subarraySum += a[i]
            else:
                # Start a new subarray with current element
                partitions += 1
                subarraySum = a[i]

        return partitions

    # Function to find the largest minimum
    # subarray sum with at most k partitions
    def largestSubarraySumMinimized(self, a, k):
        # Initialize binary search boundaries
        low = max(a)
        high = sum(a)

        # Apply binary search
        while low <= high:
            mid = (low + high) // 2
            partitions = self.countPartitions(a, mid)

            if partitions > k:
                # If partitions exceed k, increase
                # the minimum possible subarray sum
                low = mid + 1
            else:
                # If partitions are within k, try to
                # minimize the subarray sum further
                high = mid - 1

        # After binary search, 'low' will be
        # the largest minimum subarray sum with
        # at most k partitions
        return low

# TC: O(n log(capacity range + 1)).
# SC: O(1).
