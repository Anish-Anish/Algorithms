"""
Reverse Pairs

Given an integer array nums. Return the number of reverse pairs in the array.

An index pair (i, j) is called a reverse pair if:

0 <= i < j < nums.length
nums[i] > 2 * nums[j]

Example 1:
    Input: nums = [6, 4, 1, 2, 7]
    Output: 3
    Explanation:
        The reverse pairs are:
        (0, 2) : nums[0] = 6, nums[2] = 1, 6 > 2 * 1
        (0, 3) : nums[0] = 6, nums[3] = 2, 6 > 2 * 2
        (1, 2) : nums[1] = 4, nums[2] = 1, 4 > 2 * 1

Example 2:
    Input: nums = [5, 4, 4, 3, 3]
    Output: 0
    Explanation:
        No pairs satisfy both the conditons.

Constraints:
    1 <= nums.length <= 5 * 10^4
    -2^31 <= nums[i] <= 2^31 - 1
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two nested loops over pairs with i < j.
# Pattern: On small inputs, test the doubled-value condition on each pair.


class SolutionBrute:
    """
    Steps:
    - iterate in the array from 0 to N-1 to select the arr[i]. As index j should
      be greater than index i, inside loop i, run another loop i.e. j from i+1
      to N-1, and select the element arr[j].
    - Inside this second loop, check if arr[i] is greater than 2*arr[j] i.e. if
      arr[i] and arr[j] can be a pair. If they satisfy the condition, increase
      the count by 1. Finally, return the count as our answer.

    Related: Count Inversions.
    """

    # Function to count reverse
    # pairs where a[i] > 2 * a[j]
    def reversePairs(self, nums: List[int]) -> int:

        # Call countPairs with the list and its length
        return self.countPairs(nums, len(nums))

    # Helper function to count pairs
    # satisfying the condition a[i] > 2 * a[j]
    def countPairs(self, nums: List[int], n: int) -> int:

        # Initialize count of reverse pairs
        cnt = 0

        # Nested loops to check each
        # pair (i, j) where i < j
        for i in range(n):
            for j in range(i + 1, n):

                # Check if the condition
                # a[i] > 2 * a[j] holds
                if nums[i] > 2 * nums[j]:

                    # Increment count if
                    # condition is satisfied
                    cnt += 1

        # Return the total count of reverse pairs
        return cnt

# TC: O(N2), where N is size of the given array. For using nested loops here and
#     those two loops roughly run for N times.
# SC: O(1), no extra space is used to solve this problem.

# =====================================================
# Optimal:
# Approach: Merge sort + separate two-pointer count before each merge.
# Pattern: Sorted halves let one pointer count a growing valid prefix.


class Solution:
    """
    Steps:
    - The steps are basically the same as they are in the case of the merge sort
      algorithm. The change will be just in the mergeSort() function:
    - In order to count the number of pairs, keep a count variable, cnt,
      initialized to 0 beforehand inside the mergeSort().
    - Add the numbers returned by the previous mergeSort() calls. Before the
      merge step, count the number of pairs using a function, named
      countPairs(). Remember that the left half starts from low and ends at mid,
      and the right half starts from mid+1 and ends at high.
    - The steps of the countPairs() function will be as follows:
    - Declare a variable, cnt, initialized with 0 & run a loop from low to mid,
      to select an element at a time from the left half.
    - Inside that loop, use another loop to check how many elements from the
      right half can make a pair.
    - Lastly, add the total number of elements i.e. (right-(mid+1)) (where right
      = current index), to the cnt and return it.
    - Thus before the merge step in the merge sort algorithm, we will calculate
      the total number of pairs each time.

    Related: Count Inversions.
    """

    def reversePairs(self, nums):
        return self.merge_sort(nums, 0, len(nums) - 1)

    # Merge sort with reverse pair count
    def merge_sort(self, nums, low, high):
        if low >= high:
            return 0

        mid = (low + high) // 2
        cnt = 0
        cnt += self.merge_sort(nums, low, mid)
        cnt += self.merge_sort(nums, mid + 1, high)
        cnt += self.count_pairs(nums, low, mid, high)
        self.merge(nums, low, mid, high)

        return cnt

    # Count reverse pairs across two sorted halves
    def count_pairs(self, nums, low, mid, high):
        right = mid + 1
        cnt = 0

        for i in range(low, mid + 1):
            while right <= high and nums[i] > 2 * nums[right]:
                right += 1
            cnt += right - (mid + 1)

        return cnt

    # Merge function
    def merge(self, nums, low, mid, high):
        temp = []
        left, right = low, mid + 1

        while left <= mid and right <= high:
            if nums[left] <= nums[right]:
                temp.append(nums[left])
                left += 1
            else:
                temp.append(nums[right])
                right += 1

        while left <= mid:
            temp.append(nums[left])
            left += 1
        while right <= high:
            temp.append(nums[right])
            right += 1

        nums[low:high + 1] = temp

# TC: O(2N * logN), where N is size of the given array.
#     Inside the mergeSort() we call merge() and countPairs() except mergeSort()
#     itself. Now, inside the function countPairs(), though we are running a
#     nested loop, we are actually iterating the left half once and the right
#     half once in total.
#     That is why, the time complexity is O(N). And the merge() function also
#     takes O(N). The mergeSort() takes O(logN) time complexity. Therefore, the
#     overall time complexity will be O(logN x (N+N)) = O(2NxlogN)
# SC: O(N), as in the merge sort, a temporary array to store elements in sorted
#     order is used.
