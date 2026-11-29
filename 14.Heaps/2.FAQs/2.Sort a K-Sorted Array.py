"""
Sort a K-Sorted Array

You are given an integer array arr and an integer k.

The array is k-sorted, meaning every element is at most k positions away from
its correct position in the completely sorted array.

Sort the array in non-decreasing order and return the sorted array.

Your solution should take advantage of the k-sorted property rather than simply
sorting the entire array.

Example 1:
    Input: arr = [3, 1, 2, 5, 4, 7, 6], k = 2
    Output: [1, 2, 3, 4, 5, 6, 7]
    Explanation: Every element is at most 2 positions away from its position in
        the sorted array. After sorting, the array becomes [1, 2, 3, 4, 5, 6,
        7].

Example 2:
    Input: arr = [4, 2, 3, 1, 6, 5], k = 3
    Output: [1, 2, 3, 4, 5, 6]
    Explanation: The array satisfies the k = 3 condition. Sorting it gives [1,
        2, 3, 4, 5, 6].

Constraints:
    1 <= arr.size() <= 10^5
    0 <= k < arr.size()
    1 <= arr[i] <= 10^5

Worked example:
    1. In [2, 1, 4, 3], with k = 1, first compare 2 and 1.
    2. Emit 1, then let later values enter the candidate heap. The final order
       is [1, 2, 3, 4].

Source:
https://takeuforward.org/practice/dsa/sort-a-k-sorted-array
"""

# =====================================================
# Brute Force:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForce:
    """
    Steps:
    - Scan candidates directly.
    - A direct scan is practical when the candidate set is small.

    Related: Kth largest element in a stream of running integers.
    """

    # Returns the sorted array.
    def sortKSortedArray(self, arr: list[int], k: int) -> list[int]:
        nums: list[int] = arr[:]
        n: int = len(nums)

        # Place one sorted element into its final position at a time.
        for sorted_index in range(n):
            min_index: int = sorted_index
            last_candidate_index: int = min(n - 1, sorted_index + k)

            # Inspect the nearby candidate range for the smallest value.
            for candidate_index in (
                range(sorted_index + 1, last_candidate_index + 1)
            ):
                # A smaller nearby value should become the next sorted element.
                if nums[candidate_index] < nums[min_index]:
                    min_index = candidate_index

            nums[sorted_index], nums[min_index] = (
                nums[min_index], nums[sorted_index]
            )

        return nums

# TC: O(N * (K + 1)).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Use a min-heap spanning k + 1 candidates.
# Pattern: A k-sorted value cannot begin farther than k slots from its.


class Solution:
    """
    Steps:
    - Use a min-heap spanning k + 1 candidates.
    - A k-sorted value cannot begin farther than k slots from its destination.

    Related: Kth largest element in a stream of running integers.
    """

    # Returns the sorted array.
    def sortKSortedArray(self, arr: list[int], k: int) -> list[int]:
        nums: list[int] = arr[:]
        n: int = len(nums)

        # Place one sorted element into its final position at a time.
        for sorted_index in range(n):
            min_index: int = sorted_index
            last_candidate_index: int = min(n - 1, sorted_index + k)

            # Inspect the nearby candidate range for the smallest value.
            for candidate_index in (
                range(sorted_index + 1, last_candidate_index + 1)
            ):
                # A smaller nearby value should become the next sorted element.
                if nums[candidate_index] < nums[min_index]:
                    min_index = candidate_index

            nums[sorted_index], nums[min_index] = (
                nums[min_index], nums[sorted_index]
            )

        return nums

# TC: O(N * (K + 1)).
# SC: O(1).
