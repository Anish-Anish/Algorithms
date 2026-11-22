"""
Majority Element-I

Given an integer array nums of size n, return the majority element of the array.

The majority element of an array is an element that appears more than n/2 times
in the array. The array is guaranteed to have a majority element.

Example 1:
    Input: nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
    Output: 7
    Explanation:
        The number 7 appears 5 times in the 9 sized array

Example 2:
    Input: nums = [1, 1, 1, 2, 1, 2]
    Output: 1
    Explanation:
        The number 1 appears 4 times in the 6 sized array

Example 3:
    Input: nums = [-1, -1, -1, -1]
    Output: -1

Constraints:
    n == nums.length.
    1 <= n <= 10^5
    -10^4 <= nums[i] <= 10^4
    One value appears more than n/2 times.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two nested loops to count each candidate.
# Pattern: For small inputs, verify a frequency threshold by rescanning.


class SolutionBrute:
    """
    Steps:
    - Iterate in the array to select the elements of the array one by one. Now,
      for each element, run another loop and count its occurrence in the given
      array.
    - If any element occurs more than the floor of (N/2), simply return it.

    Related: Majority Element-II.
    """

    # Function to find the majority element in an array
    def majorityElement(self, nums: List[int]) -> int:

        # Size of the given array
        n = len(nums)

        # Iterate through each element of the array
        for i in range(n):

            # Counter to count occurrences of nums[i]
            cnt = 0

            # Count the frequency of nums[i] in the array
            for j in range(n):
                if nums[j] == nums[i]:
                    cnt += 1

            # Check if frequency of nums[i] is greater than n/2
            if cnt > (n // 2):
                # Return the majority element
                return nums[i]

        # Return -1 if no majority element is found
        return -1

# TC: O(N2), for nested for loops used, where N is the size of the array
# SC: O(1) as no extra space is used.

# =====================================================
# Better:
# Approach: Hash map of frequencies, followed by a threshold check.
# Pattern: Cache counts when repeated scans would recount the same values.


class SolutionBetter:
    """
    Steps:
    - Use a hashmap and store as (key, value) pairs. Here the key will be the
      element of the array and the value will be the number of times it occurs.
    - Traverse the array and update the value of the key. Simultaneously check
      if the value is greater than the floor of N/2. If yes, return the key,
      otherwise iterate forward.

    Related: Majority Element-II.
    """

    # Function to find the majority element in an array
    def majorityElement(self, nums: List[int]) -> int:

        # Size of the given array
        n = len(nums)

        # Hash map to store element counts
        mp = {}

        # Count occurrences of each element
        for num in nums:
            if num in mp:
                mp[num] += 1
            else:
                mp[num] = 1

        # Iterate through the map to
        # find the majority element
        for num, count in mp.items():
            if count > n // 2:
                return num

        # Return -1 if no majority element is found
        return -1

# TC: O(N), where N is the size of the array.
#     The code goes through the array once to count frequencies using a hash map
#     (O(N)), then checks the map to find the majority element (O(N) in the
#     worst case). Since these are separate linear operations, the overall time
#     complexity is O(N).
# SC: O(N), for using a map data structure.

# =====================================================
# Optimal:
# Approach: Boyer-Moore voting plus a verification pass.
# Pattern: A value above n/2 survives canceling pairs of different values.


class Solution:
    """
    Steps:
    - Initialize 2 variables: count for tracking the count of elements and
      element for keeping track of the element we are counting.
    - Traverse through the given array. If count is 0 then store the current
      value of the array as element .
    - If the current array value and element are the same increase the count by
      1. If they are different decrease the count by 1. The integer present in
      element should be the result expected.

    Related: Majority Element-II.
    """

    # Function to find the majority element in an array
    def majorityElement(self, nums: List[int]) -> int:

        # Size of the given array
        n = len(nums)

        # Count
        cnt = 0

        # Element
        el = 0

        # Applying the algorithm
        for num in nums:
            if cnt == 0:
                cnt = 1
                el = num
            elif el == num:
                cnt += 1
            else:
                cnt -= 1

        # Checking if the stored element
        # is the majority element
        cnt1 = nums.count(el)

        # Return element if it is a majority element
        if cnt1 > (n // 2):
            return el

        # Return -1 if no such element found
        return -1

# TC: O(N) + O(N), where N is size of the given array. The first O(N) is to
#     calculate the count and find the expected majority element. The second one
#     is to check if the expected element is the majority one or not.
# SC: O(1) no extra space used.
