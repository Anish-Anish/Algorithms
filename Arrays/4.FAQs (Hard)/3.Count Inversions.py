"""
Count Inversions

Given an integer array nums. Return the number of inversions in the array.

Two elements a[i] and a[j] form an inversion if a[i] > a[j] and i < j.

It indicates how close an array is to being sorted.
A sorted array has an inversion count of 0.
An array sorted in descending order has maximum inversion.

Example 1:
    Input: nums = [2, 3, 7, 1, 3, 5]
    Output: 5
    Explanation:
        The responsible indexes are:
        nums[0], nums[3], values: 2 > 1 & indexes: 0 < 3
        nums[1], nums[3], values: 3 > 1 & indexes: 1 < 3
        nums[2], nums[3], values: 7 > 1 & indexes: 2 < 3
        nums[2], nums[4], values: 7 > 3 & indexes: 2 < 4
        nums[2], nums[5], values: 7 > 5 & indexes: 2 < 5

Example 2:
    Input: nums = [-10, -5, 6, 11, 15, 17]
    Output: 0
    Explanation:
        nums is sorted, hence no inversions present.

Constraints:
    1 <= nums.length <= 10^5
    -10^5 <= nums[i] <= 10^5
"""

from typing import List

# =====================================================
# Brute:
# Approach: Two nested loops over pairs with i < j.
# Pattern: Small input lets you check the inversion rule on every pair.


class SolutionBrute:
    """
    Steps:
    - Iterate in array from 0 to N-1 to select the first element in the pair. As
      index j should be greater than index i, inside loop i, run another loop
      i.e. j from i+1 to N-1. Inside this second loop, check if arr[i] is
      greater than arr[j] i.e. if arr[i] and arr[j] can be an inversion pair. If
      it satisfy the condition, increase the count by 1.
    - Finally, return the count i.e. the number of such pairs.

    Related: Reverse Pairs.
    """

    # Function to find number of inversions in an array
    def numberOfInversions(self, nums: List[int]) -> int:

        # Size of the array
        n = len(nums)

        # Count the number of pairs
        cnt = 0

        for i in range(n):
            for j in range(i + 1, n):

                # If nums[i] is greater than
                # nums[j], increase count by 1
                if nums[i] > nums[j]:
                    cnt += 1

        # Return the count of inversions
        return cnt

# TC: O(N2), for using 2 nested loops, where N is the size of the array.
# SC: O(1), no extra space is used.

# =====================================================
# Optimal:
# Approach: Merge sort with cross-inversion counting during merge.
# Pattern: A smaller right value pairs with every remaining left value.


class Solution:
    """
    Steps:
    - In order to solve this, keep two pointers i and j, where i will point to
      the first index of arr1[] and j will point to the first index of arr2[].
      Now in each iteration, do the following:
    - If arr1[i] less than or equal to arr2[j]: These two elements cannot be a
      pair and so we will move the pointer i to the next position.
    - Why we moved the i pointer: We know, that the given arrays are sorted. So,
      all the elements after the pointer j, should be greater than a2[j]. Now,
      as a1[i] is smaller or equal to arr2[j], it is obvious that arr1[i] will
      be smaller or equal to all the elements after arr2[j]. We need a bigger
      value of arr1[i] to make a pair and so we move the i pointer to the next
      position i.e. next bigger value.
    - If arr1[i] greater than arr2[j]: These two elements can be a pair and so
      we will update the count of pairs. Now, here, we should observe that as
      arr1[i] is greater than arr2[j], all the elements after arr1[i] will also
      be greater than arr2[j] and so, those elements will also make pair with
      arr2[j]. So, the number of pairs added will be n1-i (where n1 = size of
      arr1[ ]). Now, we will move the j pointer to the next position.
    - The steps of the merge() function are the following:
    - In the merge function, we will use a temp array to store the elements of
      the two sorted arrays after merging. Here, the range of the left array is
      low to mid and the range for the right half is mid+1 to high.
    - Now we will take two pointers left and right, where left starts from low
      and right starts from mid+1.
    - Using a while loop( while(left <= mid && right <= high)), we will select
      two elements, one from each half, and will consider the smallest one among
      the two. Then, we will insert the smallest element in the temp array.
    - After that, the left-out elements in both halves will be copied as it is
      into the temp array. Now, we will just transfer the elements of the temp
      array to the range low to high in the original array
    - Modifications in merge() and mergeSort():
    - In order to count the number of pairs, we will keep a count variable, cnt,
      initialized to 0 beforehand inside the merge().
    - While comparing a[left] and a[right] in the 3rd step of merge(), if
      a[left] > a[right], we will simply add this line: cnt += mid-left+1 (mid+1
      = size of the left half)
    - Now, we will return this cnt from merge() to mergeSort(). Inside
      mergeSort(), we will keep another counter variable that will store the
      final answer. With this cnt, we will add the answer returned from
      mergeSort() of the left half, mergeSort() of the right half, and merge().
      Finally, we will return this cnt, as our answer from mergeSort().

    Related: Reverse Pairs.
    """


    # Merge function to count
    # inversions and merge sorted halves
    def merge(self, arr, low, mid, high):

        # Temporary array for merging
        temp = []

        # Starting indices of left and right halves
        left = low
        right = mid + 1

        # Count variable to count the pairs
        cnt = 0

        # Merge sorted halves into temp array
        while left <= mid and right <= high:
            if arr[left] <= arr[right]:

                temp.append(arr[left])
                left += 1

            else:
                temp.append(arr[right])

                # Count inversions
                cnt += (mid - left + 1)

                right += 1

        # Copy remaining elements of left half
        while left <= mid:
            temp.append(arr[left])
            left += 1

        # Copy remaining elements of right half
        while right <= high:
            temp.append(arr[right])
            right += 1

        # Copy elements from temp
        # array back to original array
        for i in range(low, high + 1):
            arr[i] = temp[i - low]

        # Return the count of inversions
        return cnt

    # Merge sort function to recursively sort and count inversions
    def mergeSort(self, arr, low, high):
        cnt = 0
        if low < high:
            mid = low + (high - low) // 2

            # Sort left half
            cnt += self.mergeSort(arr, low, mid)

            # Sort right half
            cnt += self.mergeSort(arr, mid + 1, high)

            # Merge and count inversions
            cnt += self.merge(arr, low, mid, high)
        return cnt

    # Function to find number of inversions in an array
    def numberOfInversions(self, nums):

        # Size of the array
        n = len(nums)

        # Count the number of pairs
        return self.mergeSort(nums, 0, n - 1)

# TC: O(NxlogN), where N is size of the given array. We are not changing the
#     merge sort algorithm except by adding a variable to it. So, the time
#     complexity is as same as the merge sort.
# SC: O(N), in the merge sort there is use a temporary array to store elements
#     in sorted order.
