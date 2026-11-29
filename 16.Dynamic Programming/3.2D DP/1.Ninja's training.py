"""
Ninja's training

A ninja has planned a n-day training schedule. Each day he has to perform one of
three activities - running, stealth training, or fighting practice. The same
activity cannot be done on two consecutive days and the ninja earns a specific
number of merit points, based on the activity and the given day.

Given a n x 3-sized matrix, where matrix[i][0], matrix[i][1], and matrix[i][2],
represent the merit points associated with running, stealth and fighting
practice, on the (i+1)^th day respectively. Return the maximum possible merit
points that the ninja can earn.

Example 1:
    Input: matrix = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]
    Output: 210
    Explanation:
        Day 1: fighting practice = 70
        Day 2: stealth training = 50
        Day 3: fighting practice = 90
        Total = 70 + 50 + 90 = 210
        This gives the optimal points.

Example 2:
    Input: matrix = [[70, 40, 10], [180, 20, 5], [200, 60, 30]]
    Output: 290
    Explanation:
        Day 1: running = 70
        Day 2: stealth training = 20
        Day 3: running = 200
        Total = 70 + 20 + 200 = 290
        This gives the optimal points.

Constraints:
    1 <= n <= 10^4
    n == number of rows in matrix
    3 == number of columns in matrix
    0 <= matrix[i][j] <= 1000

Worked example:
    1. On day 1 take activity 2 for 3 points from [2, 1, 3].
    2. On day 2 take activity 1 for 4 points from [3, 4, 1]. The total is 7.

Source:
https://takeuforward.org/practice/dsa/ninja's-training
"""

# =====================================================
# Recursion:
# Approach: Recursive traversal or recurrence.
# Pattern: Solve smaller states and combine their returned results.


class SolutionRecursion:
    """
    Steps:
    - Recursive traversal or recurrence.
    - Solve smaller states and combine their returned results.

    Related: House robber.
    """

    # Recursive function to calculate the
    # maximum points for the ninja training
    def func(self, day, last, points):
        # Base case
        if day == 0:
            maxi = 0

            # Calculate the maximum points for the first day
            # by choosing an activity different from last one
            for i in range(3):
                if i != last:
                    maxi = max(maxi, points[0][i])
            # Return the maximum points for the first day
            return maxi

        # Initialize max points for the current day
        maxi = 0

        # Iterate through activities for the current day
        for i in range(3):
            if i != last:
                # Calculate the points for the current activity
                # and add it to the maximum points obtained so far
                activity = points[day][i] + self.func(day - 1, i, points)
                maxi = max(maxi, activity)

        # Return the maximum points for the current day
        return maxi

    # Function to find the maximum points for ninja training
    def ninjaTraining(self, points):
        # Get the number of days
        days = len(points)

        # If there are no days, return 0
        if days == 0:
            return 0

        # Return the maximum points
        return self.func(days - 1, 3, points)

# SC: O(N).

# =====================================================
# Memoization:
# Approach: Top-down memoization.
# Pattern: Cache a state when different branches can reach it.


class SolutionMemoization:
    """
    Steps:
    - Top-down memoization.
    - Cache a state when different branches can reach it.

    Related: House robber.
    """

    # Recursive function to calculate the
    # maximum points for the ninja training
    def func(self, day, last, points, dp):
        # Check if the result for this day and
        # last activity is already computed.
        if dp[day][last] != -1:
            return dp[day][last]

        # Base case
        if day == 0:
            maxi = 0

            # Calculate the maximum points for the first day
            # by choosing an activity different from last one
            for i in range(3):
                if i != last:
                    maxi = max(maxi, points[0][i])

            # Store maximum points in the DP table and return it.
            dp[day][last] = maxi
            return dp[day][last]

        # Initialize max points for the current day
        maxi = 0

        # Iterate through activities for the current day
        for i in range(3):
            if i != last:
                # Calculate the points for the current activity
                # and add it to the maximum points obtained so far
                activity = points[day][i] + self.func(day - 1, i, points, dp)
                maxi = max(maxi, activity)

        # Store maximum points in the DP table and return it.
        dp[day][last] = maxi
        return dp[day][last]

    # Function to find the maximum points for ninja training
    def ninjaTraining(self, points):
        # Get the number of days
        days = len(points)

        # Initialize a DP table to store the computed results.
        dp = [[-1 for j in range(4)] for i in range(days)]

        # If there are no days, return 0
        if days == 0:
            return 0

        # Return the maximum points
        return self.func(days - 1, 3, points, dp)

# TC: O(N*4*3).
# SC: O(N).

# =====================================================
# Tabulation:
# Approach: Bottom-up tabulation.
# Pattern: Fill states in the order their dependencies become known.


class SolutionTabulation:
    """
    Steps:
    - Bottom-up tabulation.
    - Fill states in the order their dependencies become known.

    Related: House robber.
    """

    # Function to calculate the maximum
    # points for the ninja training
    def ninjaTraining(self, matrix):
        n = len(matrix)
        # Create a 2D DP table to store the maximum points
        dp = [[0] * 4 for _ in range(n)]

        # Initialize the DP table for the first day (day 0)
        dp[0][0] = max(matrix[0][1], matrix[0][2])
        dp[0][1] = max(matrix[0][0], matrix[0][2])
        dp[0][2] = max(matrix[0][0], matrix[0][1])
        dp[0][3] = max(matrix[0][0], max(matrix[0][1], matrix[0][2]))

        # Iterate through the days starting from day 1
        for day in range(1, n):
            for last in range(4):
                dp[day][last] = 0
                # Iterate through the tasks for the current day
                for task in range(3):
                    if task != last:
                        # Calculate the points for the current
                        # activity and add it to the maximum points
                        # obtained on the previous day
                        activity = matrix[day][task] + dp[day - 1][task]

                        # Update the maximum points for
                        # the current day and last activity
                        dp[day][last] = max(dp[day][last], activity)

        # The maximum points for the last day with
        # any activity can be found in dp[n-1][3]
        return dp[n - 1][3]

# TC: O(N*4*3).
# SC: O(N*4).

# =====================================================
# Space Optimization:
# Approach: Space-optimized dynamic programming.
# Pattern: Keep only state needed by the next transition.


class Solution:
    """
    Steps:
    - Space-optimized dynamic programming.
    - Keep only state needed by the next transition.

    Related: House robber.
    """

    # Function to calculate the maximum
    # points for the ninja training
    def ninjaTraining(self, matrix):
        n = len(matrix)

        # Initialize an array to store the maximum
        # points for the previous day's activities
        prev = [0] * 4

        # Initialize the prev array for the first day (day 0)
        prev[0] = max(matrix[0][1], matrix[0][2])
        prev[1] = max(matrix[0][0], matrix[0][2])
        prev[2] = max(matrix[0][0], matrix[0][1])
        prev[3] = max(matrix[0][0], max(matrix[0][1], matrix[0][2]))

        # Iterate through the days starting from day 1
        for day in range(1, n):
            # Initialize a temporary array to store the
            # maximum points for the current day's activities
            temp = [0] * 4

            for last in range(4):
                temp[last] = 0
                # Iterate through the tasks for the current day
                for task in range(3):
                    if task != last:
                        # Calculate the points for the current activity
                        # and add it to the maximum points obtained on
                        # the previous day
                        temp[last] = (
                            max(temp[last], matrix[day][task] + prev[task])
                        )

            # Update prev with maximum points for the current day
            prev = temp

        # The maximum points for the last day with
        # any activity can be found in prev[3]
        return prev[3]

# TC: O(N*4*3).
# SC: O(4).
