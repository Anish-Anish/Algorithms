"""
4 Sum

Given an integer array nums and an integer target. Return all quadruplets
[nums[a], nums[b], nums[c], nums[d]] such that:

a, b, c, d are all distinct valid indices of nums.
nums[a] + nums[b] + nums[c] + nums[d] == target.

Notice that the solution set must not contain duplicate quadruplets. One element
can be a part of multiple quadruplets. The output and the quadruplets can be
returned in any order.

Example 1:
    Input: nums = [1, -2, 3, 5, 7, 9], target = 7
    Output: [[-2, 1, 3, 5]]
    Explanation:
        nums[1] + nums[0] + nums[2] + nums[3] = 7

Example 2:
    Input: nums = [7, -7, 1, 2, 14, 3], target = 9
    Output: []
    Explanation:
        No quadruplets are present which add upto 9

Constraints:
    1 <= nums.length <= 200
    -10^4 <= nums[i] <= 10^4
    -10^4 <= target <= 10^4
"""

from typing import List

# =====================================================
# Brute:
# Approach: Four nested loops + sorted tuples in a hash set.
# Pattern: Try every quadruple for tiny n; normalize matches for uniqueness.


class SolutionBrute:
    """
    Steps:
    - For getting quadruplets, 4 nested loops will be used.
    - The first loop(say i) will run from 0 to n-1. Inside which, there will be
      the second loop(say j) that will run from i+1 to n-1. The third loop(say
      k) that runs from j+1 to n-1. Inside loop k, the fourth loop(say l) will
      run from k+1 to n-1, yielding 4 elements from array for considering a
      quadruplet.
    - Now, inside these four nested loops, check the sum of arr[i], arr[j],
      arr[k] and arr[l], and if it is equal to the target, sort this quadruplet
      and insert it in the set data structure declared to store ans. Finally,
      return a list of stored quadruplets.

    Related: 3 Sum and Two Sum.
    """

    # function to find quadruplets having sum equal to target
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # size of array
        n = len(nums)

        # Set to store unique quadruplets
        ans = set()

        # Checking all possible quadruplets
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    for l in range(k + 1, n):
                        # Calculate the sum of the current quadruplet
                        sum_val = nums[i] + nums[j] + nums[k] + nums[l]

                        # Check if the sum matches the target
                        if sum_val == target:
                            temp = [nums[i], nums[j], nums[k], nums[l]]
                            # Sort the quadruplet to ensure uniqueness
                            temp.sort()
                            ans.add(tuple(temp))

        return list(ans)

# TC: O(N4) for using 4 nested loops, where N is size of the array.
# SC: O(2 x no. of the quadruplets), for using a set data structure and a list
#     to store the quads.

# =====================================================
# Better:
# Approach: Three nested loops + complement hashing + sorted tuples.
# Pattern: Look up the fourth value instead of scanning a fourth loop.


class SolutionBetter:
    """
    Steps:
    - Iterate in the array from 0 to n-1 where n is the length of the array.
      Inside this loop, there will be the second loop(say j) that will run from
      i+1 to n-1. Then using a 3rd nested loop(say k) that runs from j+1 to n-1
      try to calculate the value of the fourth element i.e. target -
      (nums[i]+nums[j]+nums[k]).
    - Declare a HashSet to store the specific array elements as we intend to
      search the fourth element in that HashSet.
    - If the fourth element exists in the HashSet, sort these four values i.e.
      nums[i], nums[j], nums[k], and the fourth element, and insert it in the
      set data structure declared to store ans.
    - After that, insert the k-th element i.e. nums[k] in the HashSet as we only
      want to insert those array elements that are in between indices j and k.
      Finally, return a list of stored quadruplets stored in the set data
      structure.

    Related: 3 Sum and Two Sum.
    """

    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        n = len(nums)

        # Set to store unique quadruplets
        st = set()

        # Checking all possible quadruplets
        for i in range(n):
            for j in range(i + 1, n):
                # Set to store elements seen so far in the loop
                hashset = set()

                for k in range(j + 1, n):
                    # Calculate the fourth element needed to reach target
                    summ = nums[i] + nums[j] + nums[k]
                    fourth = target - summ

                    # Find if fourth element exists in
                    # hashset (complements seen so far)
                    if fourth in hashset:

                        # Found a quadruplet that sums up to target
                        temp = sorted([nums[i], nums[j], nums[k], fourth])
                        st.add(tuple(temp))

                    # Insert the kth element into hashset for future checks
                    hashset.add(nums[k])

        # Convert set to list (unique quadruplets)
        ans = [list(t) for t in st]
        return ans

# TC: O(N3xlog(M)), for using 3 nested loops and inside the loops there are some
#     operations on the set data structure which take log(M) time complexity,
#     where N is size of the array, M is number of elements in the set.
# SC: O(2 x no. of the quadruplets)+O(N) for using a set data structure and a
#     list to store the quads. This results in the first term. And the second
#     space is taken by the set data structure we are using to store the array
#     elements. At most, the set can contain approximately all the array
#     elements and so the space complexity is O(N).

# =====================================================
# Optimal:
# Approach: Sort + fix two values + two pointers.
# Pattern: Fix two values to reduce 4 Sum to a sorted pair search.


class Solution:
    """
    Steps:
    - Sort the entire array and iterate from 0 to n-1 in the array where n is
      length of the array, lets call the loop variable i. In each iteration, i
      will be fixed for all different values of the rest of the 3 pointers.
      Inside the loop, first check if the current and the previous element is
      the same and if it is, do nothing and continue to the next value of i.
    - After the first check inside the loop, introduce another fixed pointer
      j(runs from i+1 to n-1). Again check for duplicate elements and only
      perform any further operation if the elements are different.
    - Now, there will be 2 moving pointers i.e. k(starts from j+1) and l(starts
      from the last index). The pointer k will move forward and the pointer l
      will move backward in the array until they cross each other while the
      value of i and j will be fixed.
    - Check the sum i.e. nums[i]+nums[j]+nums[k]+nums[l], if the sum is greater,
      then the idea is to minimize the sum, hence we need lesser elements and so
      decrease the value of l and if the sum is lesser than the target, we need
      a bigger value and so we will increase the value of k.
    - If the sum is equal to the target, simply insert the quad i.e. nums[i],
      nums[j], nums[k], and nums[l] into answer and move the pointers k and l
      skipping the duplicate elements(i.e. by checking the adjacent elements
      while moving the pointers). Finally, return the list of unique
      quadruplets.

    Related: 3 Sum and Two Sum.
    """

    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        n = len(nums)

        # Sort the input array nums
        nums.sort()

        # Iterate through the array to find quadruplets
        for i in range(n):
            # Skip duplicates for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n):
                # Skip duplicates for j
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # Two pointers approach
                k = j + 1
                l = n - 1

                while k < l:
                    sum_val = nums[i] + nums[j] + nums[k] + nums[l]

                    if sum_val == target:
                        # Found a quadruplet that sums up to target
                        temp = [nums[i], nums[j], nums[k], nums[l]]
                        ans.append(temp)

                        # Skip duplicates for k and l
                        k += 1
                        l -= 1
                        while k < l and nums[k] == nums[k - 1]:
                            k += 1
                        while k < l and nums[l] == nums[l + 1]:
                            l -= 1
                    elif sum_val < target:
                        k += 1
                    else:
                        l -= 1

        return ans

# TC: O(N3), where N is the size of the given array.
#     Sorting the array takes O(NlogN) time, and the 3 nested loops take O(N3)
#     time. Thus, the overall time complexity is O(N3) + O(NlogN), which boils
#     down to O(N3).
# SC: O(no. of quadruplets), this space is only used to store the answer. No
#     extra space is used to solve this problem. So, from that perspective,
#     space complexity can be written as O(1).
