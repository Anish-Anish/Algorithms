"""
Insert Interval

Given a 2D array Intervals, where Intervals[i] = [start[i], end[i]] represents
the start and end of the ith interval, the array represents non-overlapping
intervals sorted in ascending order by start[i].

Given another array newInterval, where newInterval = [start, end] represents the
start and end of another interval, merge newInterval into Intervals such that
Intervals remain non-overlapping and sorted in ascending order by start[i].

Return Intervals after the insertion of newInterval.

Example 1:
    Input: Intervals = [ [1, 3] , [6, 9] ] , newInterval = [2, 5]
    Output: [ [1, 5] , [6, 9] ]
    Explanation: After inserting the newInterval the Intervals array becomes [
        [1, 3] , [2, 5] , [6, 9] ].
        So to make them non overlapping we can merge the intervals [1, 3] and
        [2, 5].
        So the Intervals array is [ [1, 5] , [6, 9] ].

Example 2:
    Input: Intervals = [ [1, 2] , [3, 5] , [6, 7] , [8,10] ] , newInterval = [4,
        8]
    Output: [ [1, 2] , [3, 10] ]
    Explanation: The Intervals array after inserting newInterval is [ [1, 2] ,
        [3, 5] , [4, 8] , [6, 7] , [8, 10] ].
        We merge the required intervals to make it non overlapping.
        So final array is [ [1, 2] , [3, 10] ].

Constraints:
    0 <= Intervals.length <= 10^5
    0 <= start[i] < end[i] <= 10^7
    0 <= start < end <= 10^7
    Intervals[i].length = 2
    newInterval.length = 2

Worked example:
    1. Insert [2, 8] into [[1, 2], [4, 6], [8, 10]].
    2. The first interval touches 2, so the merged range starts at 1. The middle
       interval is inside that range.
    3. The last interval touches 8 and extends the end to 10. Return [[1, 10]].

Source:
https://takeuforward.org/practice/dsa/insert-interval
"""

# =====================================================
# Solution:
# Approach: Scan the sorted intervals before, during, and after the merge.
# Pattern: Sorted, disjoint input confines the merge to one consecutive block.


class Solution:
    """
    Steps:
    - Append intervals that finish before the new interval starts.
    - Expand the new interval across every overlap, emit it, then append the
      remaining intervals.

    Related: Merge Intervals.
    """

     # To insert new interval
    def insertNewInterval(self, intervals, new_interval):
        # Initialize result
        res = []

        # Track the index
        i = 0

        # Get total intervals
        n = len(intervals)

        # Insert intervals before new_interval
        while i < n and intervals[i][1] < new_interval[0]:
            # Add intervals to the result
            # list until their end time
            # is before the start time
            # of new_interval
            res.append(intervals[i])
            # Move to next interval
            i += 1

        # Merge overlapping intervals
        while i < n and intervals[i][0] <= new_interval[1]:
            # Update the start time of new_interval to the minimum
            # of its current start time and the start time of the
            # current interval
            new_interval[0] = min(new_interval[0], intervals[i][0])
            # Update the end time of new_interval to the maximum
            # of its current end time and the end time of the
            # current interval
            new_interval[1] = max(new_interval[1], intervals[i][1])
            # Move to the next interval
            i += 1

        # Insert the merged interval
        res.append(new_interval)

        # Insert remaining
        # intervals after
        # new_interval
        while i < n:
            # Add the remaining
            # intervals after new_interval
            # to the result list
            res.append(intervals[i])
            # Move to next interval
            i += 1

        # Return result
        return res

# TC: O(N).
# SC: O(N).
