"""
Minimize Max Distance to Gas Station

Given a sorted array arr of size n, containing integer positions of n gas
stations on the X-axis, and an integer k, place k new gas stations on the
X-axis.

The new gas stations can be placed anywhere on the non-negative side of the
X-axis, including non-integer positions.

Let dist be the maximum distance between adjacent gas stations after adding the
k new gas stations.

Find the minimum value of dist.

Your answer will be accepted if it is within 1e-6 of the true value.

Example 1:
    Input: n = 10, arr = [1, 2, 3, 4, 5, 6 ,7, 8, 9, 10], k = 10
    Output: 0.50000
    Explanation:
        There are initially 10 gas stations from 1 to 10. We need to add 10 new
        gas stations.
        Place the new stations at: [1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5, 9.5,
        10.5]
        The resulting positions are: [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6,
        6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5]
        The maximum distance between adjacent gas stations is 0.5.
        Hence, the minimum possible value of dist is 0.5.

Example 2:
    Input: n = 10, arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k = 1
    Output: 1.00000
    Explanation:
        One of the possible ways to place 1 gas station is [1, 2, 3, 4, 5, 6, 7,
        8, 9, 10, 11].
        New Gas Station is at 11.
        Thus the maximum difference between adjacent gas stations is still 1.
        Hence, the value of dist is 1.
        It can be shown that there is no possible way to add 1 gas station in
        such a way that the value of dist is lower than this.

Constraints:
    10 <= n <= 5000
    0 <= arr[i] <= 10^9
    arr is sorted in a strictly increasing order^
    0 <= k <= 10^5

Worked example:
    1. With stations at 0 and 10 and one new station, a cap below 5 needs at
       least two additions.
    2. A station at 5 yields gaps of 5 and 5, so the minimum maximum gap is 5.

Source:
https://takeuforward.org/practice/dsa/minimise-max-distance-to-gas-stations
"""

import heapq
import math

# =====================================================
# Brute:
# Approach: Greedy split counts with a full scan of gaps for each station.
# Pattern: For small k, scan for the largest current gap after each placement.


class SolutionBrute:
    """
    Steps:
    - Track how many new stations belong to each original gap.
    - Repeatedly increase the split count of the gap with the largest current
      spacing.

    Related: Aggressive Cows.
    """

    # Function to minimize the maximum
    # distance between gas stations
    def minimiseMaxDistance(self, arr, k):
        n = len(arr)
        howMany = [0] * (n - 1)

        # Pick and place k gas stations
        for gasStations in range(1, k + 1):

            maxSection = -1
            maxInd = -1

            # Find the maximum section
            # and insert the gas station
            for i in range(n - 1):
                diff = arr[i + 1] - arr[i]
                sectionLength = diff / (howMany[i] + 1)

                # Update the maximum section
                # length and its index
                if sectionLength > maxSection:
                    maxSection = sectionLength
                    maxInd = i

            # Insert the current gas
            # station into the section
            howMany[maxInd] += 1

        # Find the maximum distance i.e. the answer
        maxAns = -1

        for i in range(n - 1):
            diff = arr[i + 1] - arr[i]
            sectionLength = diff / (howMany[i] + 1)
            maxAns = max(maxAns, sectionLength)

        return maxAns

# TC: O(n * (k + 1)).
# SC: O(n).

# =====================================================
# Better:
# Approach: Greedy largest-gap splitting with a priority queue.
# Pattern: A heap avoids a full scan when only one gap changes at a time.


class SolutionBetter:
    """
    Steps:
    - Push each initial gap with its index onto a max-priority queue.
    - Pop the widest current gap, add one split, and reinsert the new spacing.

    Related: Aggressive Cows.
    """

    # Function to minimize the maximum
    # distance between gas stations
    def minimiseMaxDistance(self, arr, k):

        n = len(arr)

        # Array to store how many gas
        # stations are placed in each section
        howMany = [0] * (n - 1)

        # Min heap to store sections by
        # their current maximum distance
        pq = []

        # Insert first n-1 elements into priority
        # queue with respective distance values
        for i in range(n - 1):
            heapq.heappush(pq, (-float(arr[i + 1] - arr[i]), i))

        for gasStations in range(1, k + 1):
            # Find the maximum section
            # and insert the gas station
            neg_dist, secInd = heapq.heappop(pq)

            # Get the section with maximum distance
            max_dist = -neg_dist

            # Insert current gas station into section
            howMany[secInd] += 1

            # Calculate the initial difference
            # between adjacent gas stations
            inidiff = float(arr[secInd + 1] - arr[secInd])

            # Calculate the new section length
            # after inserting another gas station
            newSecLen = inidiff / (howMany[secInd] + 1)

            # Push the updated section
            # back into the priority queue
            heapq.heappush(pq, (-newSecLen, secInd))

        # Return the maximum distance in
        # the top section of the heap
        return -pq[0][0]

# TC: O((n + k) log n).
# SC: O(n).

# =====================================================
# Optimal:
# Approach: Floating-point binary search with a station-count check.
# Pattern: Larger allowed gaps require no more stations than smaller gaps.


class Solution:
    """
    Steps:
    - For a trial maximum gap, count the new stations needed across all original
      gaps.
    - Narrow to the smallest feasible distance within the tolerance.

    Related: Aggressive Cows.
    """

    # Function to calculate the number of gas
    # stations required for given distance
    def numberOfGasStationsRequired(self, dist, arr):
        n = len(arr)
        cnt = 0
        for i in range(1, n):
            # Calculate number of gas stations
            # needed between two points
            numberInBetween = (arr[i] - arr[i - 1]) / dist

            # Adjust if exact distance fits perfectly
            if (arr[i] - arr[i - 1]) == (dist * int(numberInBetween)):
                numberInBetween -= 1

            cnt += int(numberInBetween)
        return cnt

    # Function to minimize the maximum
    # distance between gas stations
    def minimiseMaxDistance(self, arr, k):
        n = len(arr)
        low = 0
        high = 0

        # Find the maximum distance between
        # consecutive gas stations
        for i in range(n - 1):
            high = max(high, arr[i + 1] - arr[i])

        # Apply Binary search to find the
        # minimum possible maximum distance
        diff = 1e-6
        while high - low > diff:
            mid = (low + high) / 2.0
            cnt = self.numberOfGasStationsRequired(mid, arr)

            # Adjust the search range based on the
            # number of gas stations required
            if cnt > k:
                low = mid
            else:
                high = mid

        # Return the smallest maximum distance found
        return high

# TC: O(n log(max_gap / precision + 1)).
# SC: O(1).
