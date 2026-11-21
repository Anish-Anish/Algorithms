"""
Leaders in an Array

Given an integer array nums, return a list of all the leaders in the array.

A leader in an array is an element whose value is strictly greater than all
elements to its right in the given array. The rightmost element is always a
leader. The elements in the leader array must appear in the order they appear in
the nums array.

Example 1:
    Input: nums = [1, 2, 5, 3, 1, 2]
    Output: [5, 3, 2]
    Explanation:
        2 is the rightmost element, 3 is the largest element in the index range
        [3, 5], 5 is the largest element in the index range [2, 5]

Example 2:
    Input: nums = [-3, 4, 5, 1, -4, -5]
    Output: [5, 1, -4, -5]
    Explanation:
        -5 is the rightmost element, -4 is the largest element in the index
        range [4, 5], 1 is the largest element in the index range [3, 5] and 5
        is the largest element in the range [2, 5]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
"""

# =====================================================
# Brute:
# Approach: Two nested loops: check each value against its suffix.
# Pattern: A leader is defined by a comparison with every value to its right.


class SolutionBrute:
    """
    Steps:
    - Iterate through each element of the array with the variable let's say i
      and take a boolean variable leader set at true initially which will tell
      if nums[i] is a leader or not.
    - For each i, iterate through the elements to the right (from i+1 to the end
      of the array) with the variable j & check if nums[j] is greater than
      nums[i], if so, reinitialize the variable leader as false and break.
    - After exiting from the inner loop, check if leader equals true, if so add
      nums[i] to ans vector. Finally return the answer vector.

    Related: Largest Element.
    """

    # Function to find leaders in an array.
    def leaders(self, nums):
        ans = []

        # Iterate through each element in nums
        for i in range(len(nums)):
            leader = True

            # Check whether nums[i] is greater
            # than all elements to its right
            for j in range(i + 1, len(nums)):
                if nums[j] >= nums[i]:
                    # If any element to the right is greater
                    # or equal, nums[i] is not a leader
                    leader = False
                    break

            # If nums[i] is a leader, add it to the ans list
            if leader:
                ans.append(nums[i])

        # Return the leaders
        return ans

# TC: O(N2), where N is the length of the array, as two nested loops are used to
#     traverse the array.
# SC: O(N) to store the elements in the answer array and return it.
#     Note: The auxiliary space (excluding the output array) is strictly O(1)
#     since no additional intermediate data structures are utilized.

# =====================================================
# Optimal:
# Approach: Right-to-left scan with a running suffix maximum.
# Pattern: One suffix maximum answers all comparisons to the right.


class Solution:
    """
    Steps:
    - Set a variable max to the last element of the array (nums[sizeOfArray -
      1]), as the last element is always a leader.
    - Create an empty list ans to store the leader elements and add the last
      element of the array to this list initially, as it is always a leader.
    - Start from the second last element (index = sizeOfArray - 2) and move
      towards the first element (index = 0)
    - For each element, compare it with the max variable. If the current element
      is greater than max, add this element to the ans list and update max to
      the current element.
    - Reverse the ans list. It now contains all the leader elements in the order
      they appear in the array.

    Related: Largest Element.
    """

    # Function to find the leaders in an array.
    def leaders(self, nums):
        ans = []

        if not nums:
            return ans

        # Last element of the list is always a leader
        max_val = nums[-1]
        ans.append(nums[-1])

        # Check elements from right to left
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] > max_val:
                ans.append(nums[i])
                max_val = nums[i]

        # Reverse the list to match
        # the required output order
        ans.reverse()

        # Return the leaders
        return ans

# TC: O(N), where N is the length of the array. A single traversal of the array
#     is required.
# SC: O(N) to store the elements in the answer array and return it.
#     Note: The auxiliary space (excluding the output array) is strictly O(1)
#     since no additional intermediate data structures are utilized.
