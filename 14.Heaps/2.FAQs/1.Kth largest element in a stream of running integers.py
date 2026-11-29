"""
Kth largest element in a stream of running integers

Implement a class KthLargest to find the k^th largest number in a stream. It
should have the following methods:

KthLargest(int k, int [] nums) Initializes the object with the integer k and the
initial stream of numbers in nums

int add(int val) Appends the integer val to the stream and returns the k^th
largest element in the stream.

Note that it is the k^th largest element in the sorted order, not the k^th
distinct element.

Example 1:
    Input: [KthLargest(3, [1, 2, 3, 4]), add(5), add(2), add(7)]
    Output: [null, 3, 3, 4]
    Explanation: initial stream = [1, 2, 3, 4], k = 3.
        add(5): stream = [1, 2, 3, 4, 5] -> returns 3
        add(2): stream = [1, 2, 2, 3, 4, 5] -> returns 3
        add(7): stream = [1, 2, 2, 3, 4, 5, 7] -> returns 4

Example 2:
    Input: [KthLargest(2, [5, 5, 5, 5], add(2), add(6), add(60)]
    Output: [null, 5, 5, 6]
    Explanation: initial stream = [5, 5, 5, 5], k = 2.
        add(2): stream = [5, 5, 5, 5, 2] -> returns 5
        add(6): stream = [5, 5, 5, 5, 2, 6] -> returns 5
        add(60): stream = [5, 5, 5, 5, 2, 6, 60] -> returns 6

Constraints:
    1 <= Number of instructions <= 1000
    -10^4 <= val & all initial values <= 10^4
    1 <= k <= 10^4
    k - 1 <= nums.length <= 10^3
    The stream will have at least k elements after any add call.

Worked example:
    1. For k = 2, start with [4, 5] and add 6.
    2. Keep 5 and 6. The second-largest value is 5.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Heaps / FAQs
"""

import heapq

# =====================================================
# Solution:
# Approach: Keep a size-k min-heap for the top of the stream.
# Pattern: New values only matter if they enter the greatest k so far.


class KthLargest:
    """
    Steps:
    - The code maintains a min-heap of size k to keep track of the k largest
      elements seen so far in the stream.
    - During initialization, each number from the initial stream is added to the
      heap.
    - If the heap size is less than k, the number is pushed directly.

    Related: Sort a K-Sorted Array.
    """

    def __init__(self, k, nums):
        self.K = k  # Integer K
        self.pq = []  # Min-heap

        # Traverse all the elements in the array
        for num in nums:
            # If the size of min-heap is less than k
            if len(self.pq) < self.K:
                heapq.heappush(self.pq, num)  # Add the current element

            # Else if the top element is smaller than the current element
            elif num > self.pq[0]:
                heapq.heappop(self.pq)  # Pop the top element
                heapq.heappush(self.pq, num)  # Add the current element

    def add(self, val):
        # If the size of the queue is less than K
        if len(self.pq) < self.K:
            heapq.heappush(self.pq, val)

            return self.pq[0]

        # If the smallest element is less than the element to be added
        if val > self.pq[0]:
            heapq.heappop(self.pq)  # Remove the top element
            heapq.heappush(self.pq, val)  # Add the current element

        return self.pq[0]  # Return the Kth largest element
