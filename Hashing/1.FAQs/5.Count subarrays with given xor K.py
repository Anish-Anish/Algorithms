"""
Count subarrays with given xor K

Given an array of integers nums and an integer k, return the total number of
subarrays whose XOR equals to k.

Example 1:
    Input: nums = [4, 2, 2, 6, 4], k = 6
    Output: 4
    Explanation:
        The subarrays having XOR of their elements as 6 are [4, 2], [4, 2, 2, 6,
        4], [2, 2, 6], and [6]

Example 2:
    Input: nums = [5, 6, 7, 8, 9], k = 5
    Output: 2
    Explanation:
        The subarrays having XOR of their elements as 5 are [5] and [5, 6, 7, 8,
        9]

Constraints:
    1 <= nums.length <= 10^5
    1 <= nums[i] <= 10^9
    1 <= k <= 10^9

Worked example:
    1. Take nums = [2, 2, 6] and k = 6. The running XOR values are 2, 0, 6.
    2. The first two lookups find no earlier prefix with the required XOR.
    3. The last prefix needs 6 XOR 6 = 0, seen before index 0 and at index 1.
    4. Those two prefixes give [2, 2, 6] and [6], so the total is 2.

Source: https://takeuforward.org/practice/dsa/count-subarrays-with-given-xor-k
"""

# =====================================================
# Brute:
# Approach: Three nested loops over bounds and elements.
# Pattern: For tiny arrays, calculate each interval XOR directly.


class SolutionBrute:
    """
    Steps:
    - Enumerate each start and end.
    - XOR the elements between the two bounds.
    - Count the subarray if that XOR is k.

    Related: Count subarrays with given sum.
    """

    # Function to count the number of subarrays with XOR k
    def subarraysWithXorK(self, nums, k):
        n = len(nums)
        cnt = 0

        # Step 1: Generate subarrays
        for i in range(n):
            for j in range(i, n):
                xorr = 0
                # Step 2: Calculate XOR of all elements in the subarray
                for K in range(i, j + 1):
                    xorr ^= nums[K]
                # Step 3: Check XOR and count
                if xorr == k:
                    cnt += 1
        return cnt

# TC: O(n^3).
# SC: O(1).

# =====================================================
# Better:
# Approach: Two nested loops with an incremental XOR.
# Pattern: Extending an interval takes just one XOR with the new value.


class SolutionBetter:
    """
    Steps:
    - Fix a start and initialize its running XOR to zero.
    - XOR each new element as the end advances.
    - Count each extension whose XOR is k.

    Related: Count subarrays with given sum.
    """

    # Function to count the number of subarrays with XOR k
    def subarraysWithXorK(self, nums, k):
        n = len(nums)
        cnt = 0

        # Step 1: Generate subarrays
        for i in range(n):
            xorr = 0
            for j in range(i, n):
                # Step 2: Calculate XOR of all elements in the subarray
                xorr ^= nums[j]

                # Step 3: Check XOR and count
                if xorr == k:
                    cnt += 1
        return cnt

# TC: O(n^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Prefix XOR + hash map of prefix frequencies.
# Pattern: XOR cancels shared prefixes; look up earlier prefix XOR k.


class Solution:
    """
    Steps:
    - Seed the frequency map with one empty prefix of XOR zero.
    - For each new prefix, count earlier matches for prefix XOR k.
    - Record the current prefix after counting.

    Related: Count subarrays with given sum.
    """

    def subarraysWithXorK(self, nums, k):
        n = len(nums)
        xr = 0
        mpp = {}
        # setting the value of 0.
        mpp[xr] = mpp.get(xr, 0) + 1
        cnt = 0

        for i in range(n):
            # prefix XOR till index i:
            xr = xr ^ nums[i]

            # By formula: x = xr ^ k:
            x = xr ^ k

            # add the occurrence of xr ^ k to the count:
            cnt += mpp.get(x, 0)

            # Insert the prefix xor till index i into the map:
            mpp[xr] = mpp.get(xr, 0) + 1

        return cnt

# TC: O(n) average case.
# SC: O(n).
