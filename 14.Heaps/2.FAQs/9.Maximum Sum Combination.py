"""
Maximum Sum Combination

Given two integer arrays nums1 and nums2 and an integer k, return the maximum k
valid sum combinations from all possible sum combinations using the elements of
nums1 and nums2.

A valid sum combination is made by adding one element from nums1 and one element
from nums2. Return the answer in non-increasing order.

Example 1:
    Input: nums1 = [7, 3], nums2 = [1, 6], k = 2
    Output: [13, 9]
    Explanation:
        The 2 maximum combinations are made by:
        nums1[0] + nums2[1] = 13
        nums1[1] + nums2[1] = 9

Example 2:
    Input: nums1 = [3, 4, 5], nums2 = [2, 6, 3], k = 2
    Output: [11, 10]
    Explanation:
        The 2 maximum combinations are made by:
        nums1[2] + nums2[1] = 11
        nums1[1] + nums2[1] = 10

Constraints:
    n == size of nums1 & nums2
    1 <= n <= 10^5
    1 <= Each element of nums1 & nums2 <= 10^4
    1 <= k <= n * n

Worked example:
    1. For [4, 2] and [3, 1], the best sum is 4 + 3 = 7.
    2. The next best sum is 5, so the two largest sums are [7, 5].

Source:
https://takeuforward.org/practice/dsa/maximum-sum-combination
"""

import heapq

# =====================================================
# Solution:
# Approach: Explore the best remaining pair sums with a max-heap.
# Pattern: Sorted inputs let neighboring index pairs extend a candidate.


class Solution:
    """
    Steps:
    - Sort both arrays nums1 and nums2 in descending order.
    - Use a max heap (priority queue) to store sums along with index pairs (i,
      j).
    - Initially push the sum of nums1[0] + nums2[0] into the heap with indices
      (0,0).

    Related: Minimum Cost to Connect Sticks.
    """

    def maxSumCombinations(self, nums1, nums2, k):
        # Sort arrays in descending order
        nums1.sort(reverse=True)
        nums2.sort(reverse=True)

        n = len(nums1)
        max_heap = []
        visited = set()

        # Push initial sum
        heapq.heappush(max_heap, (-(nums1[0] + nums2[0]), 0, 0))
        visited.add((0, 0))
        res = []

        while k > 0 and max_heap:
            sum_val, i, j = heapq.heappop(max_heap)
            res.append(-sum_val)
            k -= 1

            if i + 1 < n and (i + 1, j) not in visited:
                heapq.heappush(max_heap, (-(nums1[i + 1] + nums2[j]), i + 1, j))
                visited.add((i + 1, j))

            if j + 1 < n and (i, j + 1) not in visited:
                heapq.heappush(max_heap, (-(nums1[i] + nums2[j + 1]), i, j + 1))
                visited.add((i, j + 1))
        return res

# TC: O(k log k).
# SC: O(k).
