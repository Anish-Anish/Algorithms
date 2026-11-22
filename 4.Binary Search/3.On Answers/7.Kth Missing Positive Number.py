"""
Kth Missing Positive Number

Given a sorted array of unique positive integers arr, your task is to return the
kᵗʰ missing positive number that is not present in arr.

The array is guaranteed to be strictly increasing, and the missing numbers are
those positive integers that do not appear in arr but would appear in a full
sequence starting from 1.

Example 1:
    Input: arr = [3, 5, 7, 10], k = 6
    Output: 9
    Explanation:
        The missing numbers are [1, 2, 4, 6, 8, 9, 11, ...]. The 6ᵗʰ missing
        number is 9.

Example 2:
    Input: arr = [1, 4, 6, 8, 9], k = 3
    Output: 5
    Explanation:
        The missing numbers are [2, 3, 5, 7, 10, ...]. The 3ʳᵈ missing number is
        5.

Constraints:
    1 <= arr.length <= 1000
    1 <= arr[i] <= 1000
    1 <= k <= 1000
    arr[i] < arr[j] for all 1 <= i < j <= arr.length

Worked example:
    1. For [2, 3, 4, 7, 11] and k = 5, there are 3 missing positives before 7
       and 6 before 11.
    2. Four listed values come before the boundary. The answer is 5 + 4 = 9.

Source: https://takeuforward.org/practice/dsa/kth-missing-positive-number
"""

# =====================================================
# Brute:
# Approach: Scan gaps and subtract the number missing in each gap.
# Pattern: The gaps directly tell you how many missing numbers to skip.


class SolutionBrute:
    """
    Steps:
    - Count the unlisted positive numbers before each next listed value.
    - Skip a whole gap if k is larger, or return the kth missing value within
      it.

    Related: Lower Bound.
    """

    # Function to find k-th missing positive number
    def find_kth_positive(self, arr, k):
        # Initialize previous number to 0
        prev = 0
        # Iterate over the array
        for num in arr:
            # Count missing numbers between prev and current
            missing = num - prev - 1
            # If k is within the missing numbers
            if k <= missing:
                return prev + k
            # Reduce k by missing numbers
            k -= missing
            # Update previous number
            prev = num
        # If k is still positive, missing number is beyond last element
        return prev + k

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search using missing count at each index.
# Pattern: At index i, arr[i] - (i + 1) counts missing positives so far.


class Solution:
    """
    Steps:
    - Find the boundary between missing counts below k and counts at least k.
    - Return k plus the number of listed values before that boundary.

    Related: Lower Bound.
    """


    def findKthPositive(self, arr, k):

        # initialize left pointer
        left = 0

        # initialize right pointer
        right = len(arr) - 1

        # perform binary search
        while left <= right:

            # compute mid index
            mid = left + (right - left) // 2

            # compute missing numbers before mid
            missing = arr[mid] - (mid + 1)

            # if missing numbers are less than k
            if missing < k:

                # move search to right half
                left = mid + 1

            else:

                # move search to left half
                right = mid - 1

        # return kth missing number
        return left + k

# TC: O(log n).
# SC: O(1).
