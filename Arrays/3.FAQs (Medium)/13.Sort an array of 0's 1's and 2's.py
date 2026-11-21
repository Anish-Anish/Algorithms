"""
Sort an array of 0's 1's and 2's

Given an array nums consisting of only 0, 1, or 2. Sort the array in
non-decreasing order.

The sorting must be done in-place, without making a copy of the original array.

Example 1:
    Input: nums = [1, 0, 2, 1, 0]
    Output: [0, 0, 1, 1, 2]
    Explanation:
        The nums array in sorted order has 2 zeroes, 2 ones and 1 two

Example 2:
    Input: nums = [0, 0, 1, 1, 1]
    Output: [0, 0, 1, 1, 1]
    Explanation:
        The nums array in sorted order has 2 zeroes, 3 ones and zero twos

Constraints:
    1 <= nums.length <= 10^5
    nums consists of 0, 1 and 2 only.
"""

# =====================================================
# Brute:
# Approach: Built-in in-place sort.
# Pattern: Use comparison sorting as a baseline when helpers are allowed.


class SolutionBrute:
    """
    Steps:
    - Sort the array using built-in function for sorting. It will manage to sort
      the array in optimal time.

    Related: Rearrange array elements by sign and Move Zeros to End.
    """

    # Function to sort the array
    def sortZeroOneTwo(self, nums):
        # Sort the list using sorted() function
        nums.sort()

# TC: O(NxlogN), where N is the size of the array. As the optimal sorting take
#     O(N * logN) time.
# SC: O(1) no extra space is used to solve the problem.

# =====================================================
# Better:
# Approach: Count 0s, 1s, and 2s, then rewrite the array.
# Pattern: A tiny value range lets counts replace comparisons.


class SolutionBetter:
    """
    Steps:
    - Initialize 3 variables to maintain the count of 0, 1 and 2 & iterate in
      the array to store the frequencies of the 0's, 1's, 2's in their
      corresponding variables.
    - Perform a 2nd traversal of array, to overwrite the array according to the
      frequencies, first filling up the indices by 0's, then by 1's and at last
      by 2's. Finally return the array.

    Related: Rearrange array elements by sign and Move Zeros to End.
    """

    # Function to sort the array containing only 0s, 1s, and 2s
    def sortZeroOneTwo(self, nums):
        cnt0 = 0
        cnt1 = 0
        cnt2 = 0

        # Counting the number of 0s, 1s, and 2s in the array
        for num in nums:
            if num == 0:
                cnt0 += 1
            elif num == 1:
                cnt1 += 1
            else:
                cnt2 += 1

        # Placing the elements in the
        # original array based on counts
        # placing 0's
        for i in range(cnt0):
            nums[i] = 0

        # placing 1's
        for i in range(cnt0, cnt0 + cnt1):
            nums[i] = 1

        # placing 2's
        for i in range(cnt0 + cnt1, len(nums)):
            nums[i] = 2

# TC: O(N)+O(N) = O(2N), where N is the size of the array. There are 2
#     traversals in the array to count the frequencies then in second iteration
#     we are overwriting.
# SC: O(1) no extra space used.

# =====================================================
# Optimal:
# Approach: Dutch national flag partition with three pointers.
# Pattern: Three categories can be grouped in one in-place pass.


class Solution:
    """
    Steps:
    - Initialize low and mid at 0 and high is sizeOfArray - 1, & iterate in the
      array until mid <= high. There can be three different values of mid
      pointer i.e. arr[mid].
    - If arr[mid] is equal to 0, swap arr[low] and arr[mid] and increment both
      low and mid. Now the subarray from index 0 to (low-1) only contains 0.
    - If arr[mid] is equal to 1, just increment the mid pointer and then the
      index (mid-1) will point to 1 as it should according to the rules.
    - If arr[mid] is equal to 2, swap arr[mid] and arr[high] and decrement high.
      Now the subarray from index high+1 to (n-1) only contains 2. In this step,
      do nothing to the mid-pointer as even after swapping, the subarray from
      mid to high(after decrementing high) might be unsorted. So, check the
      value of mid again in the next iteration. Finally, the array should be
      sorted.

    Related: Rearrange array elements by sign and Move Zeros to End.
    """

    # Function to sort the array containing only 0s, 1s, and 2s
    def sortZeroOneTwo(self, nums):
        # 3 pointers: low, mid, high
        low, mid, high = 0, 0, len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:

                # Swap nums[low] and nums[mid], then
                # move both low and mid pointers forward
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:

                # Move mid pointer forward
                mid += 1

            else:

                # Swap nums[mid] and nums[high],
                # then move high pointer backward
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

# TC: O(N), where N is the size of the array, as there is single traversal of
#     the array.
# SC: O(1), no extra space is used.
