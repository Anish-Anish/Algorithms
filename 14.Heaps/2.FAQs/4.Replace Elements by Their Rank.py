"""
Replace Elements by Their Rank

Given an array of N integers, replace each element by its rank in the array. The
rank is defined as the position of the element in the sorted unique array
(1-based).

Smaller numbers have smaller ranks.

Duplicate elements have the same rank.

The output array should contain the ranks corresponding to each element in the
original order.

Example 1:
    Input: arr = [20, 15, 26, 2, 98, 6]
    Output: [4, 3, 5, 1, 6, 2]
    Explanation:
        Sorted unique array is [2, 6, 15, 20, 26, 98]
        Ranks: 2 → 1, 6 → 2, 15 → 3, 20 → 4, 26 → 5, 98 → 6

Example 2:
    Input: arr = [1, 5, 8, 15, 8, 25, 9]
    Output: [1, 2, 3, 5, 3, 6, 4]
    Explanation:
        Sorted unique array: [1, 5, 8, 9, 15, 25]
        Ranks: 1 → 1, 5 → 2, 8 → 3, 9 → 4, 15 → 5, 25 → 6

Constraints:
    1 <= N <= 10^5
    -10^9 <= arr[i] <= 10^9

Worked example:
    1. Sort the distinct values of [40, 10, 40, 20] to [10, 20, 40].
    2. Their ranks are 1, 2, and 3. Return [3, 1, 3, 2].

Source:
https://takeuforward.org/practice/dsa/replace-elements-by-their-rank
"""

# =====================================================
# Solution:
# Approach: Assign ranks to sorted distinct values and map them back.
# Pattern: Equal values share a rank, so rank only the distinct sorted keys.


class Solution:
    """
    Steps:
    - Create a copy of the input array arr and sort it.
    - Remove duplicates using a set or unique logic.
    - Store rank for each unique element in a map (element → rank).

    Related: Merge K sorted Lists.
    """

    def replace_with_rank(self, arr):
        # Create sorted unique list
        sorted_unique = sorted(set(arr))

        # Map each number to its rank
        rank = {num: i + 1 for i, num in enumerate(sorted_unique)}

        # Replace each element with its rank
        return [rank[num] for num in arr]

# TC: O(N log N).
# SC: O(N).
