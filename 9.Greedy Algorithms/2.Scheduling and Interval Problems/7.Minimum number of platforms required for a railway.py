"""
Minimum number of platforms required for a railway

Given the arrival and departure times of all trains reaching a particular
railway station, determine the minimum number of platforms required so that no
train is kept waiting. Consider all trains arrive and depart on the same day.

In any particular instance, the same platform cannot be used for both the
departure of one train and the arrival of another train, necessitating the use
of different platforms in such cases.

Note: Time intervals are in the minutes , Leading zeros for minutes less than
1000 are optional (e.g., 0900 is the same as 900).

Example 1:
    Input: Arrival = [900, 940, 950, 1100, 1500, 1800] , Departure = [910, 1200,
        1120, 1130, 1900, 2000]
    Output: 3
    Explanation: The first , second , fifth number train can use the platform 1.
        The third and sixth train can use the platform 2.
        The fourth train will use platform 3.
        So total we need 3 different platforms for the railway station so that
        no train is kept waiting.

Example 2:
    Input: Arrival = [900, 1100, 1235] , Departure = [1000, 1200, 1240]
    Output: 1
    Explanation: All the three trains can use the platform 1.
        So we required only 1 platform.

Constraints:
    1 <= N <= 10^5
    0000 <= Arrival[i] <= Departure[i] <= 2359

Worked example:
    1. For arrivals [900, 930, 940] and departures [930, 945, 955], the first
       train arrives at 900.
    2. At 930, process the second arrival before the first departure, so the
       occupancy reaches 2.
    3. At 940, the third train raises it to 2 again. Two platforms are required.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Greedy Algorithms / Scheduling and Interval Problems
"""

# =====================================================
# Brute Force Approach:
# Approach: Count active trains at each arrival time.
# Pattern: A running occupancy count reveals the peak as events pass.


class SolutionBruteForceApproach:
    """
    Steps:
    - For each arrival, count every train whose stay covers that time, including
      the endpoints.
    - Return the largest count.

    Related: N meetings in one room.
    """

    # Function to find minimum number of platforms required
    def findPlatform(self, Arrival, Departure):
        n = len(Arrival)

        # To store the result
        ans = 1

        # Iterate on the trains platforms
        for i in range(n):

            count = 1

            # Iterate on all the trains
            for j in range(n):
                # Check with other trains
                if i != j:

                    # Check for the overlapping trains
                    if Arrival[i] >= Arrival[j] and Departure[j] >= Arrival[i]:
                        # Increment count
                        count += 1

                    # Update the minimum platforms needed
                    ans = max(ans, count)

        # Return number of platforms
        return ans

# TC: O(N2).
# SC: O(1).

# =====================================================
# Optimal Approach:
# Approach: Sweep sorted arrival and departure times with two pointers.
# Pattern: A running occupancy count reveals the peak as events pass.


class Solution:
    """
    Steps:
    - Sort the arrivals and departures separately.
    - Add an arrival before a departure on a tie, and record the maximum
      occupancy.

    Related: N meetings in one room.
    """

     #  To find number of platforms
    def findPlatform(self, Arrival, Departure):
        n = len(Arrival)

        # Sort both arrival and departure arrays
        Arrival.sort()
        Departure.sort()

        ans = 1
        count = 1
        i, j = 1, 0

        # Iterate through the arrays
        while i < n and j < n:
            if Arrival[i] <= Departure[j]:
                # Increment count
                count += 1
                i += 1
            else:
                # Decrement count
                count -= 1
                j += 1
            # Find maximum
            ans = max(ans, count)
        return ans

# TC: O(N log N).
# SC: O(1).
