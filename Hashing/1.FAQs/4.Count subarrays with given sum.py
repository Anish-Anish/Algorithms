"""
Count subarrays with given sum

Given an array of integers nums and an integer k, return the total number of
subarrays whose sum equals to k.

Example 1:
    Input: nums = [1, 1, 1], k = 2
    Output: 2
    Explanation:
        In the given array [1, 1, 1], there are two subarrays that sum up to 2:
        [1, 1] and [1, 1]. Hence, the output is 2.

Example 2:
    Input: nums = [1, 2, 3], k = 3
    Output: 2
    Explanation:
        In the given array [1, 2, 3], there are two subarrays that sum up to 3:
        [1, 2] and [3]. Hence, the output is 2.

Constraints:
    1 <= nums.length <= 10^5
    -1000 <= nums[i] <= 1000
    -10^7 <= k <= 10^7

Worked example:
    1. Take nums = [1, -1, 1] and k = 1. Start with one empty prefix of sum 0.
    2. At index 0, prefix 1 needs prefix 0. Add 1 match.
    3. At index 1, prefix 0 needs prefix -1. Add 0 matches, then store this 0.
    4. At index 2, prefix 1 finds two earlier zero prefixes. Add 2, for 3 total.

Source: https://takeuforward.org/practice/dsa/count-subarrays-with-given-sum
"""

# =====================================================
# Brute:
# Approach: Three nested loops over bounds and elements.
# Pattern: Small n allows recomputing the sum for every pair of bounds.


class SolutionBrute:
    """
    Steps:
    - Enumerate each start and end.
    - Recompute the sum of that subarray.
    - Count it when the sum equals k.

    Related: Count subarrays with given xor K.
    """

    def subarraySum(self, nums, k):
        n = len(nums)
        # Number of subarrays
        cnt = 0

        # starting index i
        for i in range(n):
            # ending index j
            for j in range(i, n):

                # calculate the sum of subarray [i...j]
                sum = 0
                for K in range(i, j + 1):
                    sum += nums[K]

                # Increase the count if sum == k:
                if sum == k:
                    cnt += 1
        return cnt

# TC: O(n^3).
# SC: O(1).

# =====================================================
# Better:
# Approach: Two nested loops with an incremental sum.
# Pattern: One new element is added per extension, so keep a running sum.


class SolutionBetter:
    """
    Steps:
    - Fix a start and reset the running sum.
    - Extend the subarray one element at a time.
    - Count each extension whose sum is k.

    Related: Count subarrays with given xor K.
    """

    def subarraySum(self, nums, k):
        n = len(nums)
        # Number of subarrays
        count = 0

        # starting index
        for startIndex in range(n):
            currentSum = 0
            # ending index
            for endIndex in range(startIndex, n):
                # calculate the sum of subarray [startIndex...endIndex]
                # sum of [startIndex..endIndex-1] + nums[endIndex]
                currentSum += nums[endIndex]

                # Increase the count if currentSum == k:
                if currentSum == k:
                    count += 1
        return count

# TC: O(n^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Prefix sum + hash map of prefix frequencies.
# Pattern: For a count, every earlier occurrence of prefix - k is a match.


class Solution:
    """
    Steps:
    - Seed the frequency map with one empty prefix of sum zero.
    - For each new prefix, add the frequency of prefix - k to the count.
    - Record the current sum after the lookup.

    Related: Count subarrays with given xor K.
    """

    def subarraySum(self, nums, k):
        n = len(nums)
        prefix_sum_map = {0: 1}
        current_prefix_sum = 0
        subarray_count = 0

        for i in range(n):
            # Add current element to the prefix sum:
            current_prefix_sum += nums[i]

            """Calculate the value to remove
           (current_prefix_sum - k)"""
            sum_to_remove = current_prefix_sum - k

            """ Add the number of subarrays
            with the sum to be removed"""
            subarray_count += prefix_sum_map.get(sum_to_remove, 0)

            """ Update the count of  current
            prefix sum in the map"""
            prefix_sum_map[current_prefix_sum] = (
                prefix_sum_map.get(current_prefix_sum, 0) + 1
            )

        return subarray_count

# TC: O(n) average case.
# SC: O(n).
