"""
Merge two sorted arrays without extra space

Given two integer arrays nums1 and nums2. Both arrays are sorted in
non-decreasing order.

Merge both the arrays into a single array sorted in non-decreasing order.

The final sorted array should be stored inside the array nums1 and it should be
done in-place.
nums1 has a length of m + n, where the first m elements denote the elements of
nums1 and rest are 0s.
nums2 has a length of n.

Example 1:
    Input: nums1 = [-5, -2, 4, 5, 0, 0, 0], nums2 = [-3, 1, 8]
    Output: [-5, -3, -2, 1, 4, 5, 8]
    Explanation:
        The merged array is: [-5, -3, -2, 1, 4, 5, 8], where [-5, -2, 4, 5] are
        from nums1 and [-3, 1, 8] are from nums2

Example 2:
    Input: nums1 = [0, 2, 7, 8, 0, 0, 0], nums2 = [-7, -3, -1]
    Output: [-7, -3, -1, 0, 2, 7, 8]
    Explanation:
        The merged array is: [-7, -3, -1, 0, 2, 7, 8], where [0, 2, 7, 8] are
        from nums1 and [-7, -3, -1] are from nums2

Constraints:
    n == nums2.length.
    m + n == nums1.length.
    0 <= n, m <= 1000
    -10^4 <= nums1[i], nums2[i] <= 10^4
    Both nums1 and nums2 are sorted in non-decreasing order.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Forward two-pointer merge into a buffer, then copy back.
# Pattern: A buffer makes a forward merge safe even with overlapping output.


class SolutionBrute:
    """
    Steps:
    - Declare a third array, arr3[] of size n+m, and two pointers i.e. left and
      right, one pointing to the first index of arr1[] and the other pointing to
      the first index of arr2[].
    - Now, if arr1[left] is less than arr2[right], insert the element arr1[left]
      into the third array and increase the left pointer by 1.
    - If arr2[right] less than arr1[left], insert the element arr2[right] into
      the third array and increase the right pointer by 1.
    - If arr1[left] is equal to arr2[right], insert any of the elements and
      increase that particular pointer by 1.
    - If one of the pointers reaches the end, then only move the other pointer
      and insert the rest of the elements of that particular array into the
      third array i.e. arr3[].
    - If we move the pointer like the above, will get the third array in the
      sorted order. Now, from sorted array arr3[], copy all the elements back to
      arr1[].

    Related: Intersection of two sorted arrays and Union of two sorted arrays.
    """

    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # Declare a 3rd array and 2 pointers:
        merged = [0] * (m + n)
        left = 0
        right = 0
        index = 0

        # Insert elements from nums1 and nums2 into
        # merged array using left and right pointers
        while left < m and right < n:
            if nums1[left] <= nums2[right]:
                merged[index] = nums1[left]
                left += 1
            else:
                merged[index] = nums2[right]
                right += 1
            index += 1

        # If right pointer reaches the end of nums2:
        while left < m:
            merged[index] = nums1[left]
            left += 1
            index += 1

        # If left pointer reaches the end of nums1:
        while right < n:
            merged[index] = nums2[right]
            right += 1
            index += 1

        # Copy elements from merged array
        # array back to nums1
        for i in range(m + n):
            nums1[i] = merged[i]

# TC: O(N+M) + O(N+m), where N and M are the sizes of the given arrays. O(N+M)
#     is for copying the elements from nums1[] and nums2[] to the third array.
#     And another O(N+M) is for filling back nums1[].
# SC: O(N+M) for using an extra array of size N+M.

# =====================================================
# Optimal-I:
# Approach: Swap out-of-order values across the boundary, then sort.
# Pattern: Separate the smaller and larger groups before ordering each side.


class SolutionOptimalI:
    """
    Steps:
    - Declare two pointers i.e. left and right. The left pointer will point to
      m-1(Basically the maximum element of the array). The right pointer will
      point to the first index of the arr2[](Basically the minimum element of
      the array).
    - Now, the left pointer will move toward index 0 and the right pointer will
      move towards the index n-1. While moving the two pointers, if arr1[left]
      is greater than arr2[right], then we will swap the elements and move the
      pointers to the next positions.
    - If arr1[left] less than or equal to arr2[right], we will stop moving the
      pointers as arr1[] and arr2[] are containing correct elements.
    - Now, arr1[] will contain all smaller elements and arr2[] will contain all
      bigger elements. Finally, we will sort the two arrays and put the elements
      of arr2[] back to arr1[] from index m to m+n-1.

    Related: Intersection of two sorted arrays and Union of two sorted arrays.
    """

    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # Pointer for nums1 (end of valid elements)
        left = m - 1

        # Pointer for nums2 (beginning of valid elements)
        right = 0

        # Swap the elements until nums1[left]
        # is smaller than nums2[right]
        while left >= 0 and right < n:
            if nums1[left] > nums2[right]:
                nums1[left], nums2[right] = nums2[right], nums1[left]
                left -= 1
                right += 1
            # break out of loop if nums1[left] > nums2[right]
            else:
                break

        # Sort nums1 from index 0 to m-1
        nums1[:m] = sorted(nums1[:m])

        # Sort nums2 from start to end
        nums2.sort()

        # Put the elements of nums2 in nums1
        for i in range(m, m + n):
            nums1[i] = nums2[i - m]

# TC: O(min(N, M)) + O(N logN) + O(M logM) + O(N), where N and M are the sizes
#     of the given arrays. O(min(N, M)) is for swapping the array elements. And
#     O(N logN) and O(M logM) are for sorting the two arrays. Another O(N) is
#     added to copy the elements from the 2nd list to the 1st list.
# SC: O(1), as no additional space is used apart from the input array. However,
#     auxiliary space used by the sorting function may vary depending on the
#     language/implementation.

# =====================================================
# Optimal-II:
# Approach: Gap-based compare and swap across both arrays.
# Pattern: Treat two arrays as one indexed range when a buffer is unavailable.


class SolutionOptimalII:
    """
    Steps:
    - Assume the two arrays as a single array and calculate the gap value i.e.
      ceil((size of arr1[] + size of arr2[]) / 2).
    - Now, until the gap value becomes 0, place two pointers in their correct
      position like the left pointer at index 0 and the right pointer at index
      (left+gap).
    - Again, iterate until the right pointer reaches the end i.e. (n+m). Inside
      the loop, check if the left pointer is inside arr1[] and the right pointer
      is in arr2[]. Then compare arr1[left] and arr2[right-n] and swap them if
      arr1[left] is greater than arr2[right-n].
    - If both the pointers are in arr2[], then compare arr1[left-n] and
      arr2[right-n] and swap them if arr1[left-n] is greater than arr2[right-n].
    - If both the pointers are in arr1[], then compare arr1[left] and
      arr2[right] and swap them if arr1[left] is greater than arr2[right].
    - After the right pointer reaches the end, we will decrease the value of the
      gap and it will become ceil(current gap / 2).
    - Finally, after performing all the operations, copy the elements of arr2 to
      arr1 and will get the merged sorted array.

    Related: Intersection of two sorted arrays and Union of two sorted arrays.
    """

    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1, m, nums2, n):
        len = n + m
        gap = (len // 2) + (len % 2)

        while gap > 0:
            left = 0
            right = left + gap
            while right < len:

                # When left in nums1[] and right in nums2[]
                if left < m and right >= m:
                    self.swapIfGreater(nums1, nums2, left, right - m)
                # When both pointers in nums2[]
                elif left >= m:
                    self.swapIfGreater(nums2, nums2, left - m, right - m)
                # When both pointers in nums1[]
                else:
                    self.swapIfGreater(nums1, nums1, left, right)

                # Increment the pointers by 1 each
                left += 1
                right += 1

            # If gap is equal, break out of the loop
            if gap == 1:
                break
            gap = (gap // 2) + (gap % 2)

        # Copy elements of nums2 into nums1
        for i in range(m, m + n):
            nums1[i] = nums2[i - m]

    # Utility function to swap elements if needed
    def swapIfGreater(self, arr1, arr2, idx1, idx2):
        if arr1[idx1] > arr2[idx2]:
            arr1[idx1], arr2[idx2] = arr2[idx2], arr1[idx1]

# TC: O((N+M)xlog(N+M)), where N and M are the sizes of the given arrays. The
#     gap is ranging from N+M to 1 and every time the gap gets divided by 2. So,
#     the time complexity of the outer loop will be O(log(N+M)). Now, for each
#     value of the gap, the inner loop can at most run for (N+M) times. So, the
#     time complexity of the inner loop will be O(N+M). So, the overall time
#     complexity will be O((N+M)xlog(N+M)).
# SC: O(1) as no additional space is used apart from the input array.

# =====================================================
# Optimal-III:
# Approach: Backward two-pointer merge into the spare slots.
# Pattern: Fill spare slots from the end to protect unread values.


class Solution:
    """
    Steps:
    - Start comparing elements from the end of both arrays.
    - Pick the larger element and place it at the current last available
      position in the first array.
    - Move the pointer of the array from which the element was taken one step
      back.
    - Repeat this process until all elements from the second array are placed.
    - The first array now contains all elements in sorted order.

    Related: Intersection of two sorted arrays and Union of two sorted arrays.
    """

    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1, m, nums2, n):
        i, j = m - 1, n - 1
        ind = m + n - 1

        # Until all the elements from nums2 are placed
        while j >= 0:
            # If nums1[i] >= nums2[j]
            if i >= 0 and nums1[i] >= nums2[j]:
                # Place the element
                nums1[ind] = nums1[i]

                # Move both indices back by one place
                ind -= 1
                i -= 1
            # Otherwise
            else:
                # Place the element
                nums1[ind] = nums2[j]

                # Move both indices back by one place
                ind -= 1
                j -= 1

# TC: O(N + M), where N and M are the sizes of the given arrays.
#     Because a single linear traversal is performed from the end of both
#     arrays, with each element being processed at most once.
# SC: O(1), as only couple of variables are used.
