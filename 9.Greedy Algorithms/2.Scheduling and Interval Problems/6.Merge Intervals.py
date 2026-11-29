"""
Merge Intervals

You are given an array intervals where intervals[i] = [startᵢ, endᵢ] represents
the inclusive interval startᵢ <= x <= endᵢ.

Your task is to merge every pair of intervals that overlap and return all the
non-overlapping intervals that completely cover the same ranges as the original
array.

Two intervals overlap if they share at least one common point (i.e. start₂ <=
end₁ and start₁ <= end₂).

Return the merged intervals in any order.

Example 1:
    Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
    Output: [[1,6],[8,10],[15,18]]
    Explanation: [1,3] and [2,6] overlap --> merge to [1,6].

Example 2:
    Input: intervals = [[1,4],[4,5]]
    Output: [[1,5]]
    Explanation: Because the end of [1,4] equals the start of [4,5], they are
        considered overlapping.

Constraints:
    1 <= intervals.length <= 10^4
    intervals[i].length == 2
    0 <= startᵢ <= endᵢ <= 10^4

Worked example:
    1. Start with [[5, 7], [1, 4], [4, 6], [9, 10]]. After sorting, [1, 4] comes
       first.
    2. [4, 6] touches it and extends the end to 6. [5, 7] overlaps and extends
       the end to 7.
    3. There is a gap before [9, 10], so return [[1, 7], [9, 10]].

Source:
https://takeuforward.org/practice/dsa/merge-intervals
"""

# =====================================================
# Solution:
# Approach: Sort by start time and merge against the last output interval.
# Pattern: Ascending starts only require checking the last merged range.


class Solution:
    """
    Steps:
    - Process the intervals by increasing start time.
    - Start a new range for a gap. Otherwise extend the last range to the
      greater end.

    Related: Insert Interval.
    """

    def merge(self, intervals):
        # Sort intervals based on starting point
        intervals.sort(key=lambda x: x[0])

        # List to store merged intervals
        merged = []

        # Traverse each interval
        for interval in intervals:
            # If merged empty or no overlap
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            # If overlap, merge by updating end
            else:
                merged[-1][1] = max(merged[-1][1], interval[1])
        return merged

# TC: O(N log N).
# SC: O(N).
