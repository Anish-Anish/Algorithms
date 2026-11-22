"""
Find peak element

Given an array arr of integers. A peak element is defined as an element greater
than both of its neighbors.

Formally, if arr[i] is the peak element, arr[i - 1] < arr[i] and arr[i + 1] <
arr[i].

Find the index(0-based) of a peak element in the array. If there are multiple
peak numbers, return the index of any peak number.

Note:

As there can be many peak values, "true" is given as output if the returned
index is a peak number, otherwise the returned value of index.
The first and last elements of the array can also be considered peak elements.
For boundary elements, assume the missing neighbor is smaller than any possible
element in the array.

Example 1:
    Input: arr = [1, 2, 3, 4, 5, 6, 7, 8, 5, 1]
    Output: 7
    Explanation:
        In this example, there is only 1 peak that is at index 7.

Example 2:
    Input: arr = [1, 2, 1, 3, 5, 6, 4]
    Output: 1
    Explanation:
        In this example, there are 2 peak numbers at indices 1 and 5. We can
        consider any of them.

Constraints:
    1 <= arr.length <= 1000
    -2^31 <= arr[i] <= 2^31 - 1
    arr[i] != arr[i + 1] for all valid i.
    For arr[0], its left element can be considered as -∞
    For arr[n-1], its right element can be considered as -∞

Worked example:
    1. For [1, 3, 2, 1], look at index 1.
    2. Its value 3 beats both neighbors, so index 1 is a valid peak.

Source: https://takeuforward.org/practice/dsa/find-peak-element
"""

# =====================================================
# Linear Search:
# Approach: Check both neighbors of each index.
# Pattern: A peak is a local comparison, so a direct scan is a baseline.


class SolutionLinearSearch:
    """
    Steps:
    - Check each value against its existing left and right neighbors.
    - Return the first index greater than both neighbors.

    Related: Find Peak Element - II.
    """

    # Function to find peak element in the array
    def findPeakElement(self, arr):
        # Size of array
        n = len(arr)

        # Iterate through the array
        # to find the peak element
        for i in range(n):

            # Check if arr[i] is a peak
            if (
                (i == 0 or arr[i - 1] < arr[i])
                and (i == n - 1 or arr[i] > arr[i + 1])
            ):

                # Return the index of peak element
                return i

        # Return -1 if no peak element
        # found (dummy return)
        return -1

# TC: O(n).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Binary search that follows an ascending slope.
# Pattern: Moving toward a larger neighbor leads to a peak on that side.


class Solution:
    """
    Steps:
    - Check the two endpoints and then the midpoint of the interior.
    - If the midpoint is not a peak, follow its larger neighbor's side.

    Related: Find Peak Element - II.
    """

    # Function to find peak element in the array
    def findPeakElement(self, arr):
        # Size of array
        n = len(arr)

        # Edge cases:
        if n == 1:
            return 0
        if arr[0] > arr[1]:
            return 0
        if arr[n - 1] > arr[n - 2]:
            return n - 1

        low = 1
        high = n - 2
        while low <= high:
            mid = (low + high) // 2

            # If arr[mid] is the peak
            if arr[mid - 1] < arr[mid] and arr[mid] > arr[mid + 1]:
                return mid

            # If we are in the left part of array
            if arr[mid] < arr[mid - 1]:
                high = mid - 1
            else:
                low = mid + 1

        # Return -1 if no peak element found
        return -1

# TC: O(log n).
# SC: O(1).
