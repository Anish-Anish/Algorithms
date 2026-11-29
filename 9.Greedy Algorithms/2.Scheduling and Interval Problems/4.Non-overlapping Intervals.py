"""
Non-overlapping Intervals

Given an array of N intervals in the form of (start[i], end[i]), where start[i]
is the starting point of the interval and end[i] is the ending point of the
interval, return the minimum number of intervals that need to be removed to make
the remaining intervals non-overlapping.

Note:

Intervals which only touch at a point are also considered as non-overlapping.
For example, [1, 3] and [3, 4] are non-overlapping.

Example 1:
    Input: Intervals = [ [1, 2] , [2, 3] , [3, 4] ,[1, 3] ]
    Output: 1
    Explanation: You can remove the interval [1, 3] to make the remaining
        interval non overlapping.

Example 2:
    Input: Intervals = [ [1, 3] , [1, 4] , [3, 5] , [3, 4] , [4, 5] ]
    Output: 2
    Explanation: You can remove the intervals [1, 4] and [3, 5] and the
        remaining intervals becomes non overlapping.

Constraints:
    1 <= Intervals.length <= 10^5
    0 <= start[i] < end[i] <= 10^5
    Intervals[i].length = 2

Worked example:
    1. For [[1, 3], [2, 4], [3, 5]], choose [1, 3] first because it ends
       earliest.
    2. [2, 4] overlaps, so skip it. [3, 5] merely touches and can stay.
    3. Keep two of the three intervals, so remove one.

Source:
https://takeuforward.org/practice/dsa/non-overlapping-intervals
"""

# =====================================================
# Solution:
# Approach: Keep a maximum-size schedule by earliest end time.
# Pattern: Removing the fewest intervals is equivalent to keeping the most.


class Solution:
    """
    Steps:
    - Sort by end time and select the first interval.
    - Accept each next start at or after the last selected end. Subtract the
      number kept from the input size.

    Related: N meetings in one room.
    """

    # Function to compare intervals based on ending times
    @staticmethod
    def comp(val1, val2):
        # Compare the ending times of the intervals
        return val1[1] < val2[1]

    # Function to count the maximum number of non-overlapping intervals
    def MaximumNonOverlappingIntervals(self, intervals):
        # Sort the intervals based on their ending times
        intervals.sort(key=lambda x: x[1])

        # Get total number of intervals
        n = len(intervals)

        # Initialize counter
        cnt = 1

        # Keep track of the ending time
        last_end_time = intervals[0][1]

        # Iterate through all intervals
        for i in range(1, n):
            # Check if the starting time of the current
            # interval is greater than or equal to the
            # ending time of the last selected interval
            if intervals[i][0] >= last_end_time:
                # Increment counter
                cnt += 1
                # Update the ending time
                last_end_time = intervals[i][1]

        return n-cnt

# TC: O(N log N + N).
# SC: O(1).
