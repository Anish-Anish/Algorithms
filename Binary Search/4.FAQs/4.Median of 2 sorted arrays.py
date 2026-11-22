"""
Median of 2 sorted arrays

Given two sorted arrays arr1 and arr2 of size m and n respectively, return the
median of the two sorted arrays.

The median is defined as the middle value of a sorted list of numbers. In case
the length of the list is even, the median is the average of the two middle
elements.

Example 1:
    Input: arr1 = [2, 4, 6], arr2 = [1, 3, 5]
    Output: 3.5
    Explanation:
        The array after merging arr1 and arr2 will be [ 1, 2, 3, 4, 5, 6 ]. As
        the length of the merged list is even, the median is the average of the
        two middle elements. Here two medians are 3 and 4. So the median will be
        the average of 3 and 4, which is 3.5.

Example 2:
    Input: arr1 = [2, 4, 6], arr2 = [1, 3]
    Output: 3.0
    Explanation:
        The array after merging arr1 and arr2 will be [ 1, 2, 3, 4, 6 ]. The
        median is simply 3.

Constraints:
    0 <= m <= 1000
    0 <= n <= 1000
    1 <= m + n <= 2000
    -10^6 <= arr1[i], arr2[i] <= 10^6

Worked example:
    1. For [1, 3] and [2, 4], place 1 and 2 to the left of the cuts.
    2. The largest left value is 2 and the smallest right value is 3. The median
       is 2.5.

Source: https://takeuforward.org/practice/dsa/median-of-2-sorted-arrays
"""

# =====================================================
# Brute:
# Approach: Merge both sorted arrays, then index the middle.
# Pattern: Sorted inputs can be merged without sorting the combined array.


class SolutionBrute:
    """
    Steps:
    - Use two pointers to merge values into a temporary list.
    - Return the middle value or the mean of the two middle values.

    Related: Kth element of 2 sorted arrays.
    """

    # Function to find the median of two sorted arrays.
    def median(self, arr1, arr2):
        # Size of two given arrays
        n1, n2 = len(arr1), len(arr2)

        merged = []
        # Apply the merge step
        i, j = 0, 0
        while i < n1 and j < n2:
            if arr1[i] < arr2[j]:
                merged.append(arr1[i])
                i += 1
            else:
                merged.append(arr2[j])
                j += 1

        # Copy the remaining elements
        while i < n1:
            merged.append(arr1[i])
            i += 1
        while j < n2:
            merged.append(arr2[j])
            j += 1

        # Find the median
        n = n1 + n2
        if n % 2 == 1:
            return float(merged[n // 2])

        median = (float(merged[n // 2]) + float(merged[(n // 2) - 1])) / 2.0
        return median

# TC: O(n + m).
# SC: O(n + m).

# =====================================================
# Better:
# Approach: Simulate a two-pointer merge and remember the middle values.
# Pattern: Only one or two ranks matter, so the merged array need not exist.


class SolutionBetter:
    """
    Steps:
    - Advance the pointer with the smaller element while tracking combined rank.
    - Save the one or two middle values and compute their median.

    Related: Kth element of 2 sorted arrays.
    """

    # Function to find the median of two sorted arrays.
    def median(self, arr1, arr2):
        # Size of two given arrays
        n1, n2 = len(arr1), len(arr2)
        n = n1 + n2  # Total size

        # Required indices for median calculation
        ind2 = n // 2
        ind1 = ind2 - 1
        cnt = 0
        ind1el, ind2el = -1, -1

        # Apply the merge step
        i, j = 0, 0
        while i < n1 and j < n2:
            if arr1[i] < arr2[j]:
                if cnt == ind1:
                    ind1el = arr1[i]
                if cnt == ind2:
                    ind2el = arr1[i]
                cnt += 1
                i += 1
            else:
                if cnt == ind1:
                    ind1el = arr2[j]
                if cnt == ind2:
                    ind2el = arr2[j]
                cnt += 1
                j += 1

        # Process the remaining elements of the unfinished array
        while i < n1:
            if cnt == ind1:
                ind1el = arr1[i]
            if cnt == ind2:
                ind2el = arr1[i]
            cnt += 1
            i += 1
        while j < n2:
            if cnt == ind1:
                ind1el = arr2[j]
            if cnt == ind2:
                ind2el = arr2[j]
            cnt += 1
            j += 1

        # Find the median
        if n % 2 == 1:
            return float(ind2el)

        return float((ind1el + ind2el) / 2)

# TC: O(n + m).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search for a valid partition of two sorted arrays.
# Pattern: A balanced cut works if both left edges fit the other right edge.


class Solution:
    """
    Steps:
    - Search cuts in the smaller array and infer the other cut from the left
      size.
    - Move the cut until both boundaries are ordered, then read the middle
      values.

    Related: Kth element of 2 sorted arrays.
    """

    # Function to find the median of two sorted arrays.
    def median(self, arr1, arr2):
        # Size of two given arrays
        n1, n2 = len(arr1), len(arr2)

        # Ensure arr1 is not larger than
        # arr2 to simplify implementation
        if n1 > n2:
            return self.median(arr2, arr1)

        n = n1 + n2
        # Length of left half
        left = (n1 + n2 + 1) // 2

        # Apply binary search
        low, high = 0, n1
        while low <= high:
            # Calculate mid index for arr1
            mid1 = (low + high) // 2

            # Calculate mid index for arr2
            mid2 = left - mid1

            # Calculate l1, l2, r1, and r2
            l1 = arr1[mid1 - 1] if mid1 > 0 else float('-inf')
            r1 = arr1[mid1] if mid1 < n1 else float('inf')
            l2 = arr2[mid2 - 1] if mid2 > 0 else float('-inf')
            r2 = arr2[mid2] if mid2 < n2 else float('inf')

            if l1 <= r2 and l2 <= r1:
                # If condition for finding median is satisfied
                if n % 2 == 1:
                    return max(l1, l2)
                else:
                    return (max(l1, l2) + min(r1, r2)) / 2.0
            elif l1 > r2:
                # Eliminate the right half of arr1
                high = mid1 - 1
            else:
                # Eliminate the left half of arr1
                low = mid1 + 1
        # Dummy statement
        return 0

# TC: O(log(min(n, m) + 1)).
# SC: O(1) plus a constant swap call.
