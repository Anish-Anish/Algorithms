"""
Remove duplicates from sorted array

Given an integer array nums sorted in non-decreasing order, remove all
duplicates in-place so that each unique element appears only once.

Return the number of unique elements in the array.

If the number of unique elements be k, then,

Change the array nums such that the first k elements of nums contain the unique
values in the order that they were present originally.
The remaining elements, as well as the size of the array does not matter in
terms of correctness.
The driver code will assess correctness by printing and checking only the first
k elements of the modified array.

An array sorted in non-decreasing order is an array where every element to the
right of an element is either equal to or greater in value than that element.

Example 1:
    Input: nums = [0, 0, 3, 3, 5, 6]
    Output: 4
    Explanation:
        Resulting array = [0, 3, 5, 6, _, _]
        There are 4 distinct elements in nums and the elements marked as _ can
        have any value.

Example 2:
    Input: nums = [-2, 2, 4, 4, 4, 4, 5, 5]
    Output: 4
    Explanation:
        Resulting array = [-2, 2, 4, 5, _, _, _, _]
        There are 4 distinct elements in nums and the elements marked as _ can
        have any value.

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    nums is sorted in non-decreasing order.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Hash set + sorting + write-back.
# Pattern: Use a set for uniqueness; sorting restores the required order.


class SolutionBrute:
    """
    Steps:
    - Declare a HashSet and traverse the array by putting every element of the
      array in the HashSet
    - Store size of the set in a variable K. Now put all elements of the set in
      the array from the starting of the array and finally return K

    Related: Move Zeros to End and Sort an array of 0's 1's and 2's.
    """

    # Function to remove duplicates from the array
    def removeDuplicates(self, nums):

        # Set data structure to store unique elements
        s = set()

        # Add all elements from array to the set
        for val in nums:
            s.add(val)

        # Get the sorted list of unique elements
        sorted_unique = sorted(s)

        # Copy unique elements from sorted list to array
        for j in range(len(sorted_unique)):
            nums[j] = sorted_unique[j]

        # Return the number of unique elements
        return len(sorted_unique)

# TC: O(N * log N) + O(N), where inserting N elements into the ordered set takes
#     O(N log N), and copying the unique elements back into the array takes
#     O(N).
# SC: O(N) because in the worst case, all the elements of the array can be
#     unique and it will take O(N) space. Here N represents the size of the
#     array.

# =====================================================
# Optimal:
# Approach: Read and write pointers over adjacent duplicates.
# Pattern: Sorted input puts equal values together, so skip repeats.


class Solution:
    """
    Steps:
    - Initialize 2 variables i as 0 and variable j as 1, where i will track the
      position of the last unique element found and j will iterate through the
      array to find new unique elements.
    - Iterate in array using j from second element to the end of the array.
    - If the element at position j is different from the element at position i,
      it means a new unique element is found. This is because the array is
      sorted in non-decreasing order, so any new element that is different from
      the previous one must be unique.
    - When a new unique element is found, increment i to move to the next
      position for storing unique elements. Copy the element at position j to
      the new position at i. This ensures that the first i + 1 elements of the
      array are all unique.
    - Continue comparing elements and updating the array until j has iterated
      through the entire array. Once the loop completes, the value of i + 1
      represents the number of unique elements in the array.

    Related: Move Zeros to End and Sort an array of 0's 1's and 2's.
    """

    # Function to remove duplicates from the list
    def removeDuplicates(self, nums: List[int]) -> int:


        # Initialize pointer for unique elements
        i = 0

        # Iterate through the list
        for j in range(1, len(nums)):
            # If current element is different
            # from the previous unique element
            if nums[i] != nums[j]:

                # Move to the next position in
                # the list for the unique element
                i += 1

                # Update the current position
                # with the unique element
                nums[i] = nums[j]

        # Return the number of unique elements
        return i + 1

# TC: O(N), for single traversal of the array, where N is the size of the array.
# SC: O(1), not using any extra space.
