"""
Longest subarray with sum K

Given an array nums of size n and an integer k, find the length of the longest
sub-array that sums to k. If no such sub-array exists, return 0.

Example 1:
    Input: nums = [10, 5, 2, 7, 1, 9], k=15
    Output: 4
    Explanation:
        The longest sub-array with a sum equal to 15 is [5, 2, 7, 1], which has
        a length of 4. This sub-array starts at index 1 and ends at index 4, and
        the sum of its elements (5 + 2 + 7 + 1) equals 15. Therefore, the length
        of this sub-array is 4.

Example 2:
    Input: nums = [-3, 2, 1], k=6
    Output: 0
    Explanation:
        There is no sub-array in the array that sums to 6. Therefore, the output
        is 0.

Constraints:
    1 <= n <= 10^5
    -10^5 <= nums[i] <= 10^5
    -10^9 <= k <= 10^9

Worked example:
    1. Take nums = [2, -1, 2, 1] and k = 3. The prefix sums are 2, 1, 3, 4.
    2. At index 2 the prefix itself sums to 3, giving length 3.
    3. At index 3 the prefix is 4. The prefix 4 - 3 = 1 first occurred at 1.
    4. The gap from index 1 to index 3 gives length 2. The maximum stays 3.

Source: https://takeuforward.org/practice/dsa/longest-subarray-with-sum-k
"""

# =====================================================
# Brute:
# Approach: Three nested loops over bounds and elements.
# Pattern: For tiny inputs, sum each candidate interval from scratch.


class SolutionBrute:
    """
    Steps:
    - Pick a start and an end for each nonempty subarray.
    - Sum the elements between those bounds.
    - For sums equal to k, keep the largest length.

    Related: Largest Subarray with Sum 0.
    """

    def longestSubarray(self, nums, k):
        n = len(nums)
        maxLength = 0

        # starting index
        for startIndex in range(n):
            # ending index
            for endIndex in range(startIndex, n):
                # add all the elements of
                # subarray = nums[startIndex...endIndex]
                currentSum = 0
                for i in range(startIndex, endIndex + 1):
                    currentSum += nums[i]

                if currentSum == k:
                    maxLength = max(maxLength, endIndex - startIndex + 1)

        return maxLength

# TC: O(n^3).
# SC: O(1).

# =====================================================
# Optimal (Positives + Negatives):
# Approach: Prefix sum + hash map of earliest indices.
# Pattern: With negatives allowed, look up prefix - k at its earliest index.


class Solution:
    """
    Steps:
    - Maintain the running prefix sum.
    - If it equals k, consider the whole prefix.
    - Look up prefix - k and use the earliest index to maximize the gap.
    - Keep the first index for each prefix sum.

    Related: Largest Subarray with Sum 0.
    """

    def longestSubarray(self, nums, k):
        n = len(nums)

        preSumMap = {}
        sum = 0
        maxLen = 0
        for i in range(n):
            # calculate the prefix sum till index i
            sum += nums[i]

            # if the sum equals k, update maxLen
            if sum == k:
                maxLen = max(maxLen, i + 1)

            # calculate the sum of remaining part i.e., sum - k
            rem = sum - k

            # calculate the length and update maxLen
            if rem in preSumMap:
                length = i - preSumMap[rem]
                maxLen = max(maxLen, length)

            # update the map if sum is not already present
            if sum not in preSumMap:
                preSumMap[sum] = i

        return maxLen

# TC: O(n) average case.
# SC: O(n).

# =====================================================
# Optimal (Only positives):
# Approach: Sliding window with a running sum.
# Pattern: Positive values make expansion raise the sum and shrinking lower it.


class SolutionOnlyPositives:
    """
    Steps:
    - Expand the window by advancing the right pointer.
    - While the sum is above k, remove elements from the left.
    - When the sum equals k, update the longest length.

    Related: Largest Subarray with Sum 0.
    """

    # Function to find the length of longest subarray having sum k
    def longestSubarray(self, nums, k):
        n = len(nums)

        # To store the maximum length of the subarray
        maxLen = 0

        # Pointers to mark the start and end of window
        left = 0
        right = 0

        # To store the sum of elements in the window
        sum = nums[0]

        # Traverse all the elements
        while right < n:

            # If the sum exceeds K, shrink the window
            while left <= right and sum > k:
                sum -= nums[left]
                left += 1

            # Store the maximum length
            if sum == k:
                maxLen = max(maxLen, right - left + 1)

            right += 1
            if right < n:
                sum += nums[right]

        return maxLen

# TC: O(n).
# SC: O(1).
