"""
Partition Array for Maximum Sum

You are given an integer array arr with length n, and an integer k.

You may partition arr into one or more contiguous sub-arrays, where each
sub-array has length in the range 1 … k (inclusive).

After you pick a partition, replace every element in each sub-array with the
maximum value found in that sub-array. The array is modified in-place for the
purpose of computing the total.

Return the largest possible sum of the entire array after performing exactly one
such partition-and-replace operation.

The test cases are guaranteed to have an answer that fits in a 32-bit signed
integer.

Example 1:
    Input: arr = [1,15,7,9,2,5,10], k = 3
    Output: 84
    Explanation:
        Choose blocks
        [1,15,7] → max = 15,
        [9] → max = 9,
        [2,5,10] → max = 10.
        The array becomes [15,15,15,9,10,10,10]; sum = 84.

Example 2:
    Input: arr = [2,2,2,2], k = 2
    Output: 8
    Explanation:
        Partition as [2,2] and [2,2]; each sub-array’s max is 2.
        The array stays [2,2,2,2] and the sum is 8.

Constraints:
    1 <= arr.length <= 500
    0 <= arr[i] <= 10⁹
    1 <= k <= arr.length

Worked example:
    1. For [1, 4, 2] and k = 2, group [1, 4] to contribute 8.
    2. Leave [2] as its own block for a total of 10.

Source:
https://takeuforward.org/practice/dsa/partition-array-for-maximum-sum
"""

k = 3

# =====================================================
# Brute Force:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForce:
    """
    Steps:
    - Define a recursive function solve(i) that returns the maximum sum from
      index i to the end of the array.
    - For each index i, try all possible subarray lengths len from 1 to k, as
      long as i + len <= n.
    - For each subarray, calculate the maximum element subMax and the sum subMax
      * len.

    Related: Palindrome partitioning II.
    """

    # Public function to start recursion and initialize memoization
    def maxSumAfterPartitioning(self, arr, k):
        # Size of the array
        n = len(arr)
        # Memoization array
        dp = [-1] * n

        # Recursive function to compute maximum sum starting at index i
        def solve(i):
            # Base case: reached end of array
            if i >= n:
                return 0
            # Return already computed result
            if dp[i] != -1:
                return dp[i]

            # Initialize maximum sum for this index
            maxSum = 0
            # Maximum in current subarray
            subMax = 0

            # Try all possible subarray lengths from 1 to k
            for length in range(1, min(k, n - i) + 1):
                # Update maximum in subarray
                subMax = max(subMax, arr[i + length - 1])
                # Calculate total sum for this partition and recurse for rest
                total = subMax * length + solve(i + length)
                # Update maximum sum
                maxSum = max(maxSum, total)

            # Memoize and return
            dp[i] = maxSum
            return maxSum

        # Start recursion from index 0
        return solve(0)

# TC: O(n * k).
# SC: O(n).

# =====================================================
# Better:
# Approach: Try each allowed first block and combine with an optimal suffix.
# Pattern: A block's contribution is its length times its largest element.


class SolutionBetter:
    """
    Steps:
    - Initialize a DP array of size n+1, where dp[i] represents the maximum sum
      for the subarray starting at index i.
    - Iterate i from n-1 down to 0 to fill the DP array.
    - For each index i, consider subarrays of length 1 to k (as long as it
      doesn't exceed the array length).

    Related: Palindrome partitioning II.
    """

    # Public function to compute maximum sum using DP
    def maxSumAfterPartitioning(self, arr, k):
        # Size of the array
        n = len(arr)
        # DP array where dp[i] stores max sum for subarray starting at i
        dp = [0] * (n + 1)

        # Iterate from end to start
        for i in range(n - 1, -1, -1):
            # Maximum sum for this index
            maxSum = 0
            # Maximum element in current subarray
            subMax = 0

            # Try all subarray lengths from 1 to k
            for length in range(1, min(k, n - i) + 1):
                # Update maximum element
                subMax = max(subMax, arr[i + length - 1])
                # Compute total sum
                total = subMax * length + dp[i + length]
                # Update maximum sum
                maxSum = max(maxSum, total)

            # Store in DP array
            dp[i] = maxSum

        # Return maximum sum for entire array
        return dp[0]

# TC: O(n * k).
# SC: O(n).

# =====================================================
# Optimal:
# Approach: Try each allowed first block and combine with an optimal suffix.
# Pattern: A block's contribution is its length times its largest element.


class Solution:
    """
    Steps:
    - Initialize a DP array of size k to store maximum sums for future k
      indices.
    - Iterate the array from the last index to the first.
    - For each index, consider all subarrays starting at that index with length
      1 to k.

    Related: Palindrome partitioning II.
    """

    def maxSumAfterPartitioning(self, arr, k):
        n = len(arr)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            curr_max = 0
            best = 0

            end = i + k
            if end > n:
                end = n

            for j in range(i, end):
                if arr[j] > curr_max:
                    curr_max = arr[j]

                total = curr_max * (j - i + 1) + dp[j + 1]
                if total > best:
                    best = total

            dp[i] = best

        return dp[0]

# TC: O(n * k).
# SC: O(k).
