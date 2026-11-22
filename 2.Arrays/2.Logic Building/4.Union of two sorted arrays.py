"""
Union of two sorted arrays

Given two sorted arrays nums1 and nums2, return an array that contains the union
of these two arrays. The elements in the union must be in ascending order.

The union of two arrays is an array where all values are distinct and are
present in either the first array, the second array, or both.

Example 1:
    Input: nums1 = [1, 2, 3, 4, 5], nums2 = [1, 2, 7]
    Output: [1, 2, 3, 4, 5, 7]
    Explanation:
        The elements 1, 2 are common to both, 3, 4, 5 are from nums1 and 7 is
        from nums2

Example 2:
    Input: nums1 = [3, 4, 6, 7, 9, 9], nums2 = [1, 5, 7, 8, 8]
    Output: [1, 3, 4, 5, 6, 7, 8, 9]
    Explanation:
        The element 7 is common to both, 3, 4, 6, 9 are from nums1 and 1, 5, 8
        is from nums2

Constraints:
    1 <= nums1.length, nums2.length <= 1000
    -10^4 <= nums1[i] , nums2[i] <= 10^4
    Both nums1 and nums2 are sorted in non-decreasing order
"""

from typing import List

# =====================================================
# Brute:
# Approach: Hash set + sorting across both arrays.
# Pattern: Use a set to combine distinct values, then sort the result.


class SolutionBrute:
    """
    Steps:
    - Declare a set s to store all the unique elements and a vector or list
      union to store the final answer.
    - Iterate through nums1 and nums 2 to store the elements in the set.
    - Now, iterate in the set and copy all the elements of the set to the answer
      vector and return it.

    Related: Intersection of two sorted arrays.
    """

    def unionArray(self, nums1, nums2):
        # Using set for storing unique elements
        s = set()
        Union = []

        # Insert all elements of nums1 into the set
        for num in nums1:
            s.add(num)

        # Insert all elements of nums2 into the set
        for num in nums2:
            s.add(num)

        # Convert the set to list to get the union
        for num in sorted(s):  # Sorting for union of sorted arrays
            Union.append(num)

        return Union

# TC: O( (M+N)log(M+N) ), at max set can store M+N elements {when there are no
#     common elements and elements in nums1 , nums2 are distntict}. So Inserting
#     M+N th element takes log(M+N) time. Upon approximation across inserting
#     all elements in worst, it would take O((M+N)log(M+N) time.
# SC: O(M+N), considering space of Union Array.

# =====================================================
# Optimal:
# Approach: Two-pointer merge with duplicate skipping.
# Pattern: Sorted inputs let you take the smaller next value in order.


class Solution:
    """
    Steps:
    - Initialize two variable i to iterate nums1 and j to iterate nums2 as 0.
    - Create an empty vector for storing the union of nums1 and nums2.
    - If current element of nums1 is equal to current element of nums2, this
      means its a common element, so insert only one element in the union &
      increment it by 1.
    - If current element of nums1 is less than current element of nums2, insert
      current element of nums1 in union. Also check if last element in union
      vector is not equal to nums1[ i ],then insert in union else don’t insert.
      After checking increment i.
    - If current element of nums1 is greater than current element of nums2,
      insert current element of nums2 in union. Similar to last point, check if
      the last element in the union vector is not equal to nums2[ j ], then
      insert in the union, else don’t insert. After checking increment j.
    - After traversing if any elements are left in nums1 or nums2 check for
      condition and insert in the union.

    Related: Intersection of two sorted arrays.
    """

    def unionArray(self, nums1: List[int], nums2: List[int]) -> List[int]:
        union = []#union set

        i, j = 0, 0
        n, m = len(nums1), len(nums2)

        while i < n and j < m:
        # case 1 and 2
            if nums1[i] <= nums2[j]:
                if not union or union[-1] != nums1[i]:
                    union.append(nums1[i])
                i += 1
        # case 3
            else:
                if not union or union[-1] != nums2[j]:
                    union.append(nums2[j])
                j += 1

        # if any elements left in nums1
        while i < n:
            if not union or union[-1] != nums1[i]:
                union.append(nums1[i])
            i += 1

        # if any elements left in nums2
        while j < m:
            if not union or union[-1] != nums2[j]:
                union.append(nums2[j])
            j += 1

        return union

# TC: O(M+N), because both the arrays must be traversed once.
# SC: O(M+N), considering the space for returning the output, which in the worst
#     case, can contain all the elements from both arrays.
