"""
N meetings in one room

Given one meeting room and N meetings represented by two arrays, start and end,
where start[i] represents the start time of the ith meeting and end[i]
represents the end time of the ith meeting, determine the maximum number of
meetings that can be accommodated in the meeting room if only one meeting can be
held at a time. A meeting starting at the same time another meeting ends is
considered overlapping.

Example 1:
    Input: Start = [1, 3, 0, 5, 8, 5] , End = [2, 4, 6, 7, 9, 9]
    Output: 4
    Explanation: The meetings that can be accommodated in meeting room are (1,2)
        , (3,4) , (5,7) , (8,9).

Example 2:
    Input: Start = [10, 12, 20] , End = [20, 25, 30]
    Output: 1
    Explanation: Given the start and end time, only one meeting can be held in
        meeting room.

Constraints:
    1 <= N <= 10^5
    0 <= start[i] < end[i] <= 10^5

Worked example:
    1. In [(1, 3), (3, 4), (4, 6), (7, 8)], choose (1, 3) first.
    2. Skip (3, 4) because it touches the chosen end. Choose (4, 6), then (7,
       8).
    3. Three meetings fit.

Source:
https://takeuforward.org/practice/dsa/n-meetings-in-one-room
"""

# =====================================================
# Solution:
# Approach: Sort meetings by end time and accept compatible starts.
# Pattern: Ending as early as possible leaves the most room for later meetings.


class Solution:
    """
    Steps:
    - Select the first meeting after sorting by end time.
    - Select another only if its start is strictly after the previous meeting's
      end.

    Related: Non-overlapping Intervals.
    """

    # Function to find the maximum number of meetings that can be held
    def maxMeetings(self, start, end):
        n = len(start)
        # List to store meetings
        meetings = []

        # Fill the meetings list with start and end times
        for i in range(n):
            meetings.append((start[i], end[i]))

        # Sort the meetings based on end times in ascending order
        meetings.sort(key=lambda x: x[1])

        # The end time of last selected meeting
        limit = meetings[0][1]
        # Initialize count
        count = 1

        # Iterate through the meetings to select the maximum number of
        # non-overlapping meetings
        for i in range(1, n):
            # If the current meeting starts after the last selected meeting ends
            if meetings[i][0] > limit:
                # Update the limit to the end time of the current meeting
                limit = meetings[i][1]
                # Increment count
                count += 1

        # Return count
        return count

# TC: O(N+N logN).
# SC: O(N).
