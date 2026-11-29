"""
Find Median from Data Stream

Implement a class that finds the median from a data stream. The median is the
middle value in an ordered integer list. If the size of the list is even, there
is no middle value, and the median is the mean of the two middle values.

Implement the MedianFInder class as follows:

MedianFinder() initializes the MedianFinder object.

void addNum(int num) adds the integer num to the data structure.

double findMedian() returns the median of all elements so far. Answers within
10^-5 of the actual answer will be accepted.

Example 1:
    Input: [MedianFinder(), addNum(1), addNum(2), addNum(3), findMedian()]
    Output: [null, null, null, null, 2]
    Explanation:
        MedianFinder(): initializes the object.
        addNum(1): adds 1 to the data structure
        addNum(2): adds 2 to the data structure
        addNum(3): adds 3 to the data structure
        findMedian(): returns 2 as the median of [1, 2, 3]

Example 2:
    Input: [MedianFinder(), addNum(1), addNum(6), findMedian(), addNum(3),
        findMedian()]
    Output: [null, null, null, 3.5, null, 3]
    Explanation:
        MedianFinder(): initializes the object.
        addNum(1): adds 1 to the data structure
        addNum(6): adds 6 to the data structure
        findMedian(): returns 3.5 as the median of [1, 6] -> (1 + 6) / 2 = 3.5
        addNum(3): adds 3 to the data structure
        findMedian(): returns 3 as the median of [1, 3, 6].

Constraints:
    1 <= Number of instructions <= 10^4
    -10^4 <= num <= 10^4
    There will be at least 1 element in the data structure before any median
        call

Worked example:
    1. Insert 2 and 8. The median is (2 + 8) / 2 = 5.
    2. Insert 4 and rebalance. The middle value is 4.

Source:
https://takeuforward.org/practice/dsa/find-median-from-data-stream
"""

import heapq

# =====================================================
# Brute Force:
# Approach: Sort and scan candidates.
# Pattern: Sorting can group values or establish priority.


class MedianFinderBruteForce:
    """
    Steps:
    - Sort and scan candidates.
    - Sorting can group values or establish priority.

    Related: Maximum Sum Combination.
    """

    # constructor
    def __init__(self):
        # list to store numbers
        self.nums = []

    # addNum: append number to list
    def addNum(self, num: int) -> None:
        # append
        self.nums.append(num)

    # findMedian: sort and compute median
    def findMedian(self) -> float:
        # if empty return 0.0
        if not self.nums:
            return 0.0
        # make a sorted copy
        sorted_nums = sorted(self.nums)
        # size
        n = len(sorted_nums)
        # odd size -> middle element
        if n % 2 == 1:
            return float(sorted_nums[n // 2])
        # even size -> average of two middles
        a = sorted_nums[n // 2 - 1]
        b = sorted_nums[n // 2]
        return (a + b) / 2.0

# SC: O(n).

# =====================================================
# Optimal:
# Approach: Use two heaps to balance the lower and upper halves.
# Pattern: The middle value or two middle values lie at the heap roots.


class MedianFinder:
    """
    Steps:
    - Use two heaps to balance the lower and upper halves.
    - The middle value or two middle values lie at the heap roots.

    Related: Maximum Sum Combination.
    """

    def __init__(self):
        self.mx = []
        self.mn = []

    def addNum(self, num):
        if not self.mx or num <= -self.mx[0]:
            heapq.heappush(self.mx, -num)
        else:
            heapq.heappush(self.mn, num)

        if len(self.mx) > len(self.mn) + 1:
            heapq.heappush(self.mn, -heapq.heappop(self.mx))
        elif len(self.mn) > len(self.mx):
            heapq.heappush(self.mx, -heapq.heappop(self.mn))

    def findMedian(self):
        if len(self.mx) == len(self.mn):
            return (-self.mx[0] + self.mn[0]) / 2
        return -self.mx[0]

# SC: O(n).
