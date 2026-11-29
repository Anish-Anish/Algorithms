"""
Shortest Job First

A software engineer is tasked with using the shortest job first (SJF) policy to
calculate the average waiting time for each process. The shortest job first also
known as shortest job next (SJN) scheduling policy selects the waiting process
with the least execution time to run next.

You are given an array of integers bt of size n representing the burst times
(execution times) of n processes.

Your task is to calculate the average waiting time for all processes when
scheduled using the SJF policy. The waiting time of a process is the total time
a process has to wait before its execution starts, which is the sum of burst
times of all previously executed processes.

Return the floor of the average waiting time, i.e., the largest whole number
less than or equal to the actual average.

Example 1:
    Input: bt = [4, 1, 3, 7, 2]
    Output: 4
    Explanation: The total waiting time is 20.
        So the average waiting time will be 20/5 => 4.

Example 2:
    Input: bt = [1, 2, 3, 4]
    Output: 2
    Explanation: The total waiting time is 10.
        So the average waiting time will be 10/4 => 2.

Constraints:
    1 <= n <= 10^5
    1 <= bt[i] <= 10^5

Worked example:
    1. Sort burst times [5, 1, 2] to [1, 2, 5].
    2. The three jobs wait 0, 1, and 3 time units. The total is 4, and floor(4 /
       3) is 1.

Source:
https://takeuforward.org/practice/dsa/shortest-job-first
"""

# =====================================================
# Solution:
# Approach: Sort by burst time and accumulate waiting times.
# Pattern: With all jobs available, shorter jobs first reduce later waits.


class Solution:
    """
    Steps:
    - Sort the burst times from shortest to longest.
    - Add elapsed time to the waiting total before running each job, then floor
      the average.

    Related: Job sequencing Problem.
    """

    # Function to calculate total waiting
    # time using Shortest Job First algorithm
    def solve(self, bt):
        # Sort jobs in ascending order
        bt.sort()

        # Initialize total waiting time
        wait_time = 0
        # Initialize total time taken
        total_time = 0
        # Get number of jobs
        n = len(bt)

        # Iterate to calculate waiting time
        for i in range(n):
            wait_time += total_time
            total_time += bt[i]

        # Return average waiting time
        return wait_time // n

# TC: O(N logN + N).
# SC: O(1).
