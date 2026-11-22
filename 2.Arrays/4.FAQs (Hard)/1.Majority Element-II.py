"""
Majority Element-II

Given an integer array nums of size n. Return all elements which appear more
than n/3 times in the array. The output can be returned in any order.

Example 1:
    Input: nums = [1, 2, 1, 1, 3, 2]
    Output: [1]
    Explanation:
        Here, n / 3 = 6 / 3 = 2.
        Therefore the elements appearing 3 or more times is : [1]

Example 2:
    Input: nums = [1, 2, 1, 1, 3, 2, 2]
    Output: [1, 2]
    Explanation:
        Here, n / 3 = 7 / 3 = 2.
        Therefore the elements appearing 3 or more times is : [1, 2]

Constraints:
    n == nums.length.
    2 <= n <= 10^5
    -10^4 <= nums[i] <= 10^4
"""

from typing import List
from collections import defaultdict

# =====================================================
# Brute:
# Approach: Two nested loops to count each candidate.
# Pattern: For small n, check each candidate against the n/3 threshold.


class SolutionBrute:
    """
    Steps:
    - Iterate in the array to select the elements of the array one by one. Now,
      for each unique element, run another loop and count its occurrence in the
      given array. If any element occurs more than the floor of (N/3), include
      it in our answer.
    - While traversing if any element that is already included in our answer is
      found, just skip it. When the answer array size is already 2, break out of
      loop, as there cant be more than 2 elements.
    - Return the answer array or -1 if no such element is found.

    Related: Majority Element-I.
    """

    # Function to find majority elements in an array
    def majorityElementTwo(self, nums: List[int]) -> List[int]:

        # Size of the array
        n = len(nums)

        # List of answers
        result = []

        for i in range(n):
            # Checking if nums[i] is not
            # already part of the answer
            if len(result) == 0 or result[0] != nums[i]:

                cnt = 0

                for j in range(n):
                    # counting the frequency of nums[i]
                    if nums[j] == nums[i]:
                        cnt += 1

                # check if frequency is greater than n/3
                if cnt > (n // 3):
                    result.append(nums[i])

            # if result size is equal to 2 break out of loop
            if len(result) == 2:
                break

        # return the majority elements
        return result

# TC: O(N2), where N is the size of the array. As for every element of the array
#     the inner loop runs for N times.
# SC: O(1) the space used is so small that it can be considered constant.

# =====================================================
# Better:
# Approach: Hash map of counts with a threshold-crossing check.
# Pattern: Record the first crossing to emit each qualifying value once.


class SolutionBetter:
    """
    Steps:
    - Use a hashmap and store the elements as pairs. (Can also use frequency
      array based on the size of nums). Here the key will be the element of the
      array and the value will be the number of times it occurs.
    - Traverse the whole array and update the occurrence of each element.
    - After that, check the map if the value for any element is greater than the
      floor of N/3. If yes, include it in the answer. Else, iterate forward. At
      any point if we find that the size of answer array is 2, break out of the
      loop. Finally, return the answer.

    Related: Majority Element-I.
    """

    # Function to find majority elements in an array
    def majorityElementTwo(self, nums: List[int]) -> List[int]:
        # Size of the array
        n = len(nums)

        # List of answers
        result = []

        # Declaring a map
        mpp = defaultdict(int)

        # Least occurrence of the majority element
        mini = n // 3 + 1

        # Storing the elements with its occurrence
        for num in nums:
            mpp[num] += 1

            # Checking if num is the majority element
            if mpp[num] == mini:
                result.append(num)

            # If result size is equal to 2 break out of loop
            if len(result) == 2:
                break

        # Return the majority elements
        return result

# TC: O(N), where N is size of the given array. For using an unordered map data
#     structure, where insertion in the map takes O(1) time and we are doing it
#     for N elements. On using map instead, the first term will be O(N*logN) for
#     the best and average case and for the worst case, it will be O(N2).
# SC: O(N) for uing a map data structure. A list that stores a maximum of 2
#     elements is also used, but that space used is so small that it can be
#     considered constant.

# =====================================================
# Optimal:
# Approach: Two-candidate Boyer-Moore voting plus verification.
# Pattern: At most two values exceed n/3, so track two candidates.


class Solution:
    """
    Steps:
    - Initialize 4 variables: cnt1 & cnt2 for tracking the counts of elements
      and el1 & el2 for storing the majority of elements.
    - Traverse through the given array. If cnt1 is 0 and the current element is
      not el2 then store the current element of the array as el1 along with
      increasing the cnt1 value by 1.
    - If cnt2 is 0 and the current element is not el1 then store the current
      element of the array as el2 along with increasing the cnt2 value by 1.
    - If the current element and el1 are the same increase the cnt1 by 1 and if
      the current element and el2 are the same increase the cnt2 by 1.
    - Other than all the above cases decrease cnt1 and cnt2 by 1. The integers
      present in el1 & el2 should be the result we are expecting. So, using
      another loop, to manually check their counts if they are greater than the
      floor(N/3).

    Related: Majority Element-I.
    """

    # Function to find majority elements in an array
    def majorityElementTwo(self, nums: List[int]) -> List[int]:

        # Size of the array
        n = len(nums)

        # Counts for elements el1 and el2
        cnt1, cnt2 = 0, 0

        # Initialize Element 1 and
        # Element 2 with INT_MIN value
        el1, el2 = float('-inf'), float('-inf')

        # Find the potential candidates using
        # Boyer Moore's Voting Algorithm
        for num in nums:
            if cnt1 == 0 and el2 != num:
                cnt1 = 1
                # Initialize el1 as num
                el1 = num
            elif cnt2 == 0 and el1 != num:
                cnt2 = 1
                # Initialize el2 as num
                el2 = num
            elif num == el1:
                # Increment count for el1
                cnt1 += 1
            elif num == el2:
                # Increment count for el2
                cnt2 += 1
            else:
                # Decrement count for el1
                cnt1 -= 1
                # Decrement count for el2
                cnt2 -= 1

        # Validate the candidates by counting occurrences in nums
        # Reset counts for el1 and el2
        cnt1, cnt2 = 0, 0

        for num in nums:
            if num == el1:
                # Count occurrences of el1
                cnt1 += 1
            if num == el2:
                # Count occurrences of el2
                cnt2 += 1

        # Determine the minimum count
        # required for a majority element
        mini = n // 3 + 1

        # List of answers
        result = []

        # Add elements to the result list
        # if they appear more than n/3 times
        if cnt1 >= mini:
            result.append(el1)

        if cnt2 >= mini and el1 != el2:
            # Avoid adding duplicate if el1 == el2
            result.append(el2)

        # Uncomment the following line if you want to sort the answer list
        # result.sort() # TC --> O(2*log2) ~ O(1);

        # return the majority elements
        return result

# TC: O(N) + O(N), where N is size of the given array. The first O(N) is to
#     calculate the counts and find the expected majority elements. The second
#     one is to check if the calculated elements are the majority ones or not.
# SC: O(1) for only using a list that stores a maximum of 2 elements. The space
#     used is so small that it can be considered constant.
