"""
3 Sum

Given an integer array nums. Return all triplets such that:

i != j, i != k, and j != k
nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets. One element
can be a part of multiple triplets. The output and the triplets can be returned
in any order.

Example 1:
    Input: nums = [2, -2, 0, 3, -3, 5]
    Output: [[-2, 0, 2], [-3, -2, 5], [-3, 0, 3]]
    Explanation:
        nums[1] + nums[2] + nums[0] = 0
        nums[4] + nums[1] + nums[5] = 0
        nums[4] + nums[2] + nums[3] = 0

Example 2:
    Input: nums = [2, -1, -1, 3, -1]
    Output: [[-1, -1, 2]]
    Explanation:
        nums[1] + nums[2] + nums[0] = 0
        Note that we have used two -1s as they are separate elements with
        different indexes
        But we have not used the -1 at index 4 as that would create a duplicate
        triplet

Constraints:
    1 <= nums.length <= 3000
    -10^4 <= nums[i] <= 10^4
"""

from typing import List

# =====================================================
# Brute:
# Approach: Three nested loops + sorted tuples in a hash set.
# Pattern: For small n, try every triple; sort matches into uniform keys.


class SolutionBrute:
    """
    Steps:
    - Declare a set to store unique triplets that sum up to zero.
    - Use three nested loops to consider every possible triplet in the array:
    - Outer loop i runs from 0 to n-3.
    - Middle loop j runs from i+1 to n-2.
    - Inner loop k runs from j+1 to n-1.
    - For each triplet (nums[i], nums[j], nums[k]), check if their sum equals
      zero.
    - If yes, sort the triplet to maintain a consistent order and insert it into
      the set to avoid duplicates.
    - After processing all triplets, convert the set into a vector and return it
      as the final result.

    Related: 4 Sum and Two Sum.
    """

    # Function to find triplets having sum equals to target
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Set to store unique triplets
        triplet_set = set()

        n = len(nums)

        # Check all possible triplets
        for i in range(n - 2):
            for j in range(i + 1, n - 1):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        # Found a triplet that sums up to target
                        temp = [nums[i], nums[j], nums[k]]

                        # Sort the triplet to ensure
                        # uniqueness when storing in set
                        temp.sort()
                        triplet_set.add(tuple(temp))

        # Convert set to list of lists (unique triplets)
        ans = [list(triplet) for triplet in triplet_set]

        # Return the ans
        return ans

# =====================================================
# Better:
# Approach: Two nested loops + complement hashing + sorted tuples.
# Pattern: Fix one value, then use a hash set to solve the remaining sum.


class SolutionBetter:
    """
    Steps:
    - Declare a set data structure to store unique triplets. Then iterate in the
      array lets call the variable i from index 0 to n -1. Inside it, there will
      be the second loop(say j) that will run from i+1 to n-1.
    - Declare another HashSet to store the array elements as we intend to search
      for the third element using this HashSet.
    - Inside the nested loop, calculate the value of the third element i.e.
      -(arr[i]+arr[j]).
    - If the third element exists in the HashSet, sort these 3 values i.e.
      arr[i], arr[j], and the third element, and insert it in the set data
      structure declared in step 1.
    - After that, insert the j-th element i.e. arr[j] in the HashSet as we only
      want to insert those array elements that are in between indices i and j.
      Finally, return a list of triplets stored in the set data structure.

    Related: 4 Sum and Two Sum.
    """

    # Function to find triplets having sum equals to 0
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Set to store unique triplets
        triplet_set = set()

        n = len(nums)

        # Check all possible triplets
        for i in range(n):
            # Set to store elements seen so far in the loop
            hashset = set()

            for j in range(i + 1, n):
                # Calculate the 3rd element needed to reach target
                third =  - (nums[i] + nums[j])

                # Find if third element exists in
                # hashset (complements seen so far)
                if third in hashset:
                    # Found a triplet that sums up to target
                    temp = [nums[i], nums[j], third]

                    # Sort the triplet to ensure
                    # uniqueness when storing in set
                    temp.sort()
                    triplet_set.add(tuple(temp))

                # Insert the current element
                # into hashset for future checks
                hashset.add(nums[j])

        # Convert set to list of lists (unique triplets)
        ans = [list(triplet) for triplet in triplet_set]

        # Return the ans
        return ans

# TC: O(N2 x log(no. of unique triplets)), where N is size of the array.
#     Inserting triplets into the set takes O(log(no. of unique triplets)) time
#     complexity. However, we are not considering the time complexity of
#     sorting, as we are only sorting 3 elements each time.
#     Note: For Java (HashSet), insertion operation takes O(1) time. Thus, the
#     overall time complexity for Java code will be O(N2)
# SC: O(2 x no. of the unique triplets) + O(N) for using a set data structure
#     and a list to store the triplets and extra O(N) for storing the array
#     elements in another set.

# =====================================================
# Optimal:
# Approach: Sort + fix one value + two pointers.
# Pattern: A fixed first value reduces 3 Sum to a sorted pair search.


class Solution:
    """
    Steps:
    - Sort the entire array & iterate from 0 to n-1 in the array, lets call the
      loop variable i. In each iteration, this value will be fixed for all
      different values of the rest of the 2 pointers.
    - Inside the loop, first check if the current and the previous element is
      the same and if it is, do nothing and continue to the next value of i.
    - After that, there will be 2 moving pointers i.e. j(starts from i+1) and
      k(starts from the last index). The pointer j will move forward and the
      pointer k will move backward until they cross each other while the value
      of i will be fixed.
    - Now check the sum of arr[i] and arr[j] and arr[k]. If the sum is exceeding
      target, then the ask is to use lesser valued elements and so decrease the
      value of k(i.e. k--). If the sum is lesser than the target, we need a
      bigger value and so increase the value of j (i.e. j++).
    - If the sum is equal to the target, simply insert the triplet i.e. arr[i],
      arr[j], arr[k] into answer data structure and move the pointers j and k
      skipping the duplicate elements(i.e. by checking the adjacent elements
      while moving the pointers). Finally, return the list of unique triplets.

    Related: 4 Sum and Two Sum.
    """

    # Function to find triplets having sum equals to target
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # List to store the triplets that sum up to target
        ans = []

        n = len(nums)

        # Sort the input array nums
        nums.sort()

        # Iterate through the array to find triplets
        for i in range(n):
            # Skip duplicates
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Two pointers approach
            j = i + 1
            k = n - 1

            while j < k:
                sum_val = nums[i] + nums[j] + nums[k]

                if sum_val < 0:
                    j += 1
                elif sum_val > 0:
                    k -= 1
                else:
                    # Found a triplet that sums up to target
                    temp = [nums[i], nums[j], nums[k]]
                    ans.append(temp)

                    # Skip duplicates
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return ans

# TC: O(NlogN)+O(N2), where N is size of the array. As the pointer i, is running
#     for approximately N times. And both the pointers j and k combined can run
#     for approximately N times including the operation of skipping duplicates.
#     So the total time complexity will be O(N2).
# SC: O(1), no extra space is used.
