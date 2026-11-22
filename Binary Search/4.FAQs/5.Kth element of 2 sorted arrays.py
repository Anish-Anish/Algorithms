"""
Kth element of 2 sorted arrays

Given two sorted arrays a and b of size m and n respectively. Find the kth
element of the final sorted array.

Example 1:
    Input: a = [2, 3, 6, 7, 9], b = [1, 4, 8, 10], k = 5
    Output: 6
    Explanation:
        The final sorted array would be [1, 2, 3, 4, 6, 7, 8, 9, 10]. The 5th
        element of this array is 6.

Example 2:
    Input: a = [100, 112, 256, 349, 770], b = [72, 86, 113, 119, 265, 445, 892],
        k = 7
    Output: 256
    Explanation:
        Final sorted array is - [72, 86, 100, 112, 113, 119, 256, 265, 349, 445,
        770, 892], 7th element of this array is 256.

Constraints:
    1 <= m, n <= 10^4
    0 <= arr1[i[, arr2[i] < 10^9
    1 <= k <= m+n

Worked example:
    1. For [2, 4], [1, 3, 5], and k = 4, put [2, 4] and [1, 3] on the left.
    2. The cut is valid because 4 <= 5. The largest left value, 4, is the
       answer.

Source: https://takeuforward.org/practice/dsa/kth-element-of-2-sorted-arrays
"""

# =====================================================
# Solution:
# Approach: Binary search for a two-array partition with k items on the left.
# Pattern: For a valid partition, the largest of the first k values is kth.


class Solution:
    """
    Steps:
    - Choose the cut in the shorter array and use k minus that cut for the
      other.
    - Find a cut where every left value is at most every right value.

    Related: Median of 2 sorted arrays.
    """

    def kthElement(self, a, b, k):
        m = len(a)
        n = len(b)

        # Ensure a is smaller array for optimization
        if m > n:
            # Swap a and b
            return self.kthElement(b, a, k)

        # Length of the left half
        left = k

        # Apply binary search
        low = max(0, k - n)
        high = min(k, m)
        while low <= high:
            mid1 = (low + high) >> 1
            mid2 = left - mid1

            # Initialize l1, l2, r1, r2
            l1 = a[mid1 - 1] if mid1 > 0 else float('-inf')
            l2 = b[mid2 - 1] if mid2 > 0 else float('-inf')
            r1 = a[mid1] if mid1 < m else float('inf')
            r2 = b[mid2] if mid2 < n else float('inf')

            # Check if we have found the answer
            if l1 <= r2 and l2 <= r1:
                return max(l1, l2)
            elif l1 > r2:
                # Eliminate the right half
                high = mid1 - 1
            else:
                # Eliminate the left half
                low = mid1 + 1

        # Dummy return statement
        return -1

# TC: O(log(min(n, m) + 1)).
# SC: O(1) plus a constant swap call.
