"""
Task Scheduler

You are given a list of tasks represented by uppercase English letters ('A' to
'Z'), and an integer n representing a cooldown interval between two same tasks.

Each task takes exactly 1 CPU interval to complete.

Tasks can be executed in any order, but identical tasks must be separated by at
least n intervals, during which the CPU may remain idle or execute other tasks.

Return the minimum number of CPU intervals required to complete all the tasks.

Example 1:
    Input: tasks = ["A","A","A","B","B","B"], n = 2
    Output: 8
    Explanation:
        One valid execution order is:
        A -> B -> idle -> A -> B -> idle -> A -> B
        Total intervals = 8

Example 2:
    Input: tasks = ["A","C","A","B","D","B"], n = 1
    Output: 6
    Explanation:
        A possible execution:
        A -> B -> C -> D -> A -> B
        No idle interval is needed as cooldown = 1.

Constraints:
    1 <= tasks.length <= 10^4
    tasks[i] is an uppercase English letter from 'A' to 'Z'
    0 <= n <= 100

Worked example:
    1. With AAABBB and cooldown 2, alternate A, B, idle twice.
    2. Finish with A, B. The schedule uses eight slots.

Source:
https://takeuforward.org/practice/dsa/task-scheduler
"""

from collections import Counter

# =====================================================
# Solution:
# Approach: Schedule the most frequent tasks around the cooldown.
# Pattern: The largest frequencies determine how many gaps may need idle time.


class Solution:
    """
    Steps:
    - Count the frequency of each task (since there are only 26 uppercase
      letters, we can use a fixed-size array).
    - Find the maximum frequency, maxFreq, and how many tasks have this
      frequency (maxCount).
    - Compute the minimum required intervals using the formula.

    Related: Replace Elements by Their Rank.
    """

    def leastInterval(self, tasks, n):
        freq = Counter(tasks)
        maxFreq = max(freq.values())
        maxCount = list(freq.values()).count(maxFreq)

        partCount = maxFreq - 1
        partLength = n + 1
        emptySlots = partCount * partLength + maxCount

        return max(len(tasks), emptySlots)

# TC: O(N).
# SC: O(1).
