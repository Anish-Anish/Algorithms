"""
Job sequencing Problem

Given an 2D array Jobs of size Nx3, where Jobs[i][0] represents JobID ,
Jobs[i][1] represents Deadline , Jobs[i][2] represents Profit associated with
that job. Each Job takes 1 unit of time to complete and only one job can be
scheduled at a time.

The profit associated with a job is earned only if it is completed by its
deadline. Find the number of jobs and maximum profit.

Example 1:
    Input: Jobs = [ [1, 4, 20] , [2, 1, 10] , [3, 1, 40] , [4, 1, 30] ]
    Output: 2 60
    Explanation: Job with JobID 3 can be performed at time t=1 giving a profit
        of 40.
        Job with JobID 1 can be performed at time t=2 giving a profit of 20.
        No more jobs can be scheduled, So total Profit = 40 + 20 => 60.
        Total number of jobs completed are two, JobID 1, JobID 3.
        So answer is 2 60.

Example 2:
    Input: Jobs = [ [1, 2, 100] , [2, 1, 19] , [3, 2, 27] , [4, 1, 25] , [5, 1,
        15] ]
    Output: 2 127
    Explanation: Job with JobID 1 can be performed at time time t=1 giving a
        profit of 100.
        Job with JobID 3 can be performed at time t=2 giving a profit of 27.
        No more jobs can be scheduled, So total Profit = 100 + 27 => 127.
        Total number of jobs completed are two, JobID 1, JobID 3.
        So answer is 2 127.

Constraints:
    1 <= N <= 10^4
    1 <= Deadline <= N
    1 <= Profit <= 500

Worked example:
    1. For jobs [[1, 2, 25], [2, 1, 40], [3, 2, 10]], try job 2 first and use
       slot 1.
    2. Job 1 uses slot 2. Job 3 finds both slots filled.
    3. Two jobs are scheduled, for a total profit of 65.

Source:
https://takeuforward.org/practice/dsa/job-sequencing-problem
"""

# =====================================================
# Solution:
# Approach: Sort by profit and fill the latest free deadline slot.
# Pattern: Late placement saves earlier slots for tighter deadlines.


class Solution:
    """
    Steps:
    - Process jobs from highest to lowest profit.
    - For each job, scan backward from its deadline and reserve the first free
      slot.

    Related: Shortest Job First.
    """

    # Function to calculate maximum profit
    def JobScheduling(self, Jobs):
        # Sort jobs based on profit in descending order
        Jobs.sort(key=lambda x: -x[2])

        # Total number of jobs
        n = len(Jobs)

        # Get the maximum deadline to complete the jobs
        maxDeadline = -1
        for it in Jobs:
            maxDeadline = max(maxDeadline, it[1])

        # Initialize a hash table to store selected jobs
        hash = [-1] * (maxDeadline)

        # Initialize count
        cnt = 0

        # Initialize the total profit earned
        totalProfit = 0

        # Iterate over each job
        for i in range(n):

            # Iterate over each deadline slot
            # starting from the job's deadline
            for j in range(Jobs[i][1] - 1, -1, -1):

                # If the current deadline slot is available
                if hash[j] == -1:
                    cnt += 1 # Count of selected jobs
                    hash[j] = Jobs[i][0] # Mark the job as selected
                    totalProfit += Jobs[i][2] # Update the total profit

                    # Move to the next job
                    break

        # Return the list
        return [cnt, totalProfit]

# TC: O(N logN + N2).
# SC: O(N).
