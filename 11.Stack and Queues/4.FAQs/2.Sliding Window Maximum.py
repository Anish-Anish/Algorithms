"""
Sliding Window Maximum

Given an array of integers arr, there is a sliding window of size k which is
moving from the very left of the array to the very right. You can only see the k
numbers in the window. Each time the sliding window moves right by one position.
Return the max sliding window.

Example 1:
    Input: arr = [4, 0, -1, 3, 5, 3, 6, 8], k = 3
    Output: [4, 3, 5, 5, 6, 8]
    Explanation:
        For each window of size k=3, we find the maximum element in the window
        and add it to our output array.

Example 2:
    Input: arr = [20, 25], k = 2
    Output: [25]
    Explanation: There’s just one window of size 2 that is possible and the
        maximum of the two elements is our answer.

Constraints:
    1 <= arr.length <= 10^5
    -10^4 <= arr[i] <= 10^4
    1 <= k <= arr.length

Worked example:
    1. For [2, 5, 1, 4, 3] and k = 3, the first window [2, 5, 1] has maximum 5.
    2. The next window [5, 1, 4] still has maximum 5.
    3. When that 5 expires, [1, 4, 3] has maximum 4. Return [5, 5, 4].

Source:
https://takeuforward.org/practice/dsa/sliding-window-maximum
"""

from collections import deque

# =====================================================
# Brute:
# Approach: Scan each fixed-length window for its maximum.
# Pattern: Independent scans work when window sizes are small.


class SolutionBrute:
    """
    Steps:
    - Visit every possible start.
    - Find the largest value across the next k positions and append it.

    Related: Next Greater Element.
    """

    # Function to get the maximum sliding window
    def maxSlidingWindow(self, arr, k):

        n = len(arr) # Size of array

        # To store the answer
        ans = []

        # Traverse on the array for valid window
        for i in range(n - k + 1):

            # To store the maximum of the window
            maxi = arr[i]

            # Traverse the window
            for j in range(i, i + k):
                # Update the maximum
                maxi = max(maxi, arr[j])

            # Add the maximum to the result
            ans.append(maxi)

        # Return the stored result
        return ans

# TC: O((N-K)*K).
# SC: O(N-K).

# =====================================================
# Optimal:
# Approach: Use a deque of indices with decreasing values.
# Pattern: A newer larger value outlasts any smaller value at the back.


class Solution:
    """
    Steps:
    - Remove expired indices from the front and dominated indices from the back.
    - Insert the new index. Read the maximum at the front once the window is
      full.

    Related: Next Greater Element.
    """

    # Function to get the maximum sliding window
    def maxSlidingWindow(self, arr, k):

        n = len(arr) # Size of array

        # To store the answer
        ans = []

        # Deque data structure
        dq = deque()

        # Traverse the array
        for i in range(n):

            # Update deque to maintain current window
            if dq and dq[0] <= (i - k):
                dq.popleft()

            # Maintain the monotonic (decreasing)
            # order of elements in deque
            while dq and arr[dq[-1]] <= arr[i]:
                dq.pop()

            # Add current element's index to the deque
            dq.append(i)

            # Store the maximum element from
            # the first window possible
            if i >= (k - 1):
                ans.append(arr[dq[0]])

        # Return the stored result
        return ans

# TC: O(N).
# SC: O(N-K).
