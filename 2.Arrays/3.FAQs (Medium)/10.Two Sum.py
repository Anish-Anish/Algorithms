"""
Two Sum

Given an integer array nums and an integer target, return the zero-based
indices of two elements in nums that add up to target.

Each input will have exactly one solution, and the same element cannot be used
twice. Return the answer in any order.

Example 1:
    Input: nums = [1, 6, 2, 10, 3], target = 7
    Output: [0, 1]
    Explanation:
        nums[0] + nums[1] = 1 + 6 = 7

Example 2:
    Input: nums = [1, 3, 5, -7, 6, -3], target = 0
    Output: [1, 5]
    Explanation:
        nums[1] + nums[5] = 3 + (-3) = 0

Example 3:
    Input: nums = [-6, 7, 1, -7, 6, 2], target = 3
    Output: [2, 5]

Constraints:
    2 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    -10^5 <= target <= 10^5
    Only one valid answer exists.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two nested loops over index pairs.
# Pattern: Small input makes it practical to try every distinct pair.


class SolutionBrute:
    """
    Steps:
    - Iterate in array from 0 to last index of the array (lets call this
      variable i). Now, run another loop say(j) from i+1 to last index of the
      array.
    - If sum of arr[i] and arr[j] equals to target then return the i and j. If
      no such indices are found then return -1 and -1.

    Related: 3 Sum and 4 Sum.
    """

    # Function to find two indices in the array `nums`
    # such that their elements sum up to `target`.
    def twoSum(self,nums: List[int], target: int) -> List[int]:

        n = len(nums)
        # Create ans list to store the indices
        ans = [0, 0]
        for i in range(n):
            for j in range(i + 1, n):

                # If nums[i] + nums[j] is equal to target
                # put i and j in ans
                if nums[i] + nums[j] == target:
                    ans[0] = i
                    ans[1] = j
                    return ans

        # Return [-1, -1] if no such pair is found
        return [-1, -1]

# TC: O(N 2), For using two nested loops to traverse the array, where N is the
#     length of that array.
# SC: O(1), not using extra space.

# =====================================================
# Better:
# Approach: One pass with a hash map of previously seen indices.
# Pattern: For a fixed target, look up target minus the current value.


class SolutionBetter:
    """
    Steps:
    - Iterate in array from 0 to last index of the array (lets call this
      variable i).
    - Then check if the other required element(i.e. target-arr[i]) exists in the
      hashMap.
    - If that element exists, then return the current index i.e. i, and the
      index of the element found using map.
    - If that element does not exist, then just store the current element in the
      hashMap along with its index. Because in the future, the current element
      might be a part of our answer.
    - If at the end we have traversed whole array and no pair is found, that
      means that the target is unachievable. In this case, return {-1, -1}.

    Related: 3 Sum and 4 Sum.
    """

    # Function to find two indices in the array `nums`
    # such that their elements sum up to `target`.
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary to store (element, index) pairs
        mpp = {}

        # Length of the nums list
        n = len(nums)

        for i in range(n):
            # Current number in the list
            num = nums[i]

            # Number needed to reach the target
            more_needed = target - num

            # Check if complement exists in dictionary
            if more_needed in mpp:
                # Return the indices of the two
                # numbers that sum up to target
                return [mpp[more_needed], i]

            # Store current number and
            # its index in dictionary
            mpp[num] = i

        # If no such pair found, return [-1, -1]
        return [-1, -1]

# TC: O(N), where N is the size of the array. The loop runs N times in the worst
#     case and searching in a hashmap takes O(1) generally. So the time
#     complexity is O(N).
#     Note:In the worst case(which rarely happens), the unordered_map takes O(N)
#     to find an element. In that case, the time complexity will be O(N2). If we
#     use map instead of unordered_map, the time complexity will be O(N* logN)
#     as the map data structure takes logN time to find an element.
# SC: O(N) for using the map data structure.

# =====================================================
# Optimal:
# Approach: Sort value-index pairs, then use two pointers.
# Pattern: Sorted sums tell you which end to move; save original indices.


class Solution:
    """
    Steps:
    - Sort the given array and initialize two pointers i.e. left, which points
      to the 0th index, and right, which points to the last index.
    - Now, using a loop, check the sum of arr[left] and arr[right] until left
      less than right.
    - If sum of arr[left] and arr[right] greater than target, decrement the
      right pointer.
    - If sum of arr[left] and arr[right] less than target, increment the left
      pointer.
    - If sum of arr[left] and arr[right] equals to target, return the result.
      Finally, if no results are found we will return {-1, -1}.

    Related: 3 Sum and 4 Sum.
    """

    # Function to find two indices in the array `nums`
    # such that their elements sum up to `target`.
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Size of the nums array
        n = len(nums)

        # List to store indices of two numbers
        ans = [-1, -1]

        # 2D list to store [element, index] pairs
        eleIndex = []
        for i in range(len(nums)):
            eleIndex.append([nums[i], i])

        # Sort eleIndex by the first
        # element in ascending order
        eleIndex.sort(key=lambda x: x[0])

        # Two pointers: one starting
        # from left and one from right
        left, right = 0, n - 1

        while left < right:
            # Calculate sum of elements
            # at left and right pointers
            sum_val = eleIndex[left][0] + eleIndex[right][0]

            if sum_val == target:

                # If sum equals target,
                # store indices and return
                ans[0] = eleIndex[left][1]
                ans[1] = eleIndex[right][1]
                return ans

            elif sum_val < target:

                # If sum is less than target,
                # move left pointer to the right
                left += 1

            else:

                # If sum is greater than target,
                # move right pointer to the left
                right -= 1

        # If no such pair found, return [-1, -1]
        return ans

# TC: O(N) + O(N*logN), where N is size of the array. As the loop will run at
#     most N times & sorting the array will take N * logN time complexity.
# SC: O(N), because of the external data structure created to store the array
#     elements along with their indices
