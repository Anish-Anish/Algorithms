"""
Intersection of two sorted arrays

Given two sorted arrays, nums1 and nums2, return an array containing the
intersection of these two arrays. Each element in the result must appear as many
times as it appears in both arrays; that is, if an element appears x times in
nums1 and y times in nums2, it should appear min(x, y) times in the result.

The intersection of two arrays is an array where all values are present in both
arrays. Since both input arrays are sorted, the resulting intersection array
should also be in sorted order.

Example 1:
    Input: nums1 = [1, 2, 2, 3, 5], nums2 = [1, 2, 7]
    Output: [1, 2]
    Explanation:
        The elements 1, 2 are the only elements present in both nums1 and nums2

Example 2:
    Input: nums1 = [1, 2, 2, 3, 3, 3], nums2 = [2, 3, 3, 4, 5, 7]
    Output: [2, 3, 3]
    Explanation:
        The element 2 appears in both arrays only one time.
        The element 3 appears in both arrays two times so we add element 3 equal
        to its number of occurrences.

Constraints:
    1 <= nums1.length, nums2.length <= 1000
    -10^4 <= nums1[i], nums2[i] <= 10^4
    Both nums1 and nums2 are sorted in non-decreasing order.
"""

from typing import List

# =====================================================
# Brute:
# Approach: Nested while loops with visited flags.
# Pattern: Each matching occurrence is used once, so mark its index.


class SolutionBrute:
    """
    Steps:
    - Create an array called visited of the same size as nums2 to keep track of
      elements that have already been checked in nums2.
    - Iterate through loop (let's call the loop variable i) to go through each
      element in nums1.
    - For each element in nums1, use another for loop (let's call the loop
      variable j) to iterate through nums2.
    - For each element nums1[i], check if it is equal to nums2[j] and also
      ensure visited[j] is 0 (meaning this element of nums2 has not been visited
      yet).
    - If both conditions are met, add nums1[i] to the result array ans and mark
      visited[j] as 1 to indicate that nums2[j] has been processed.
    - Repeat the above steps until all elements in nums1 have been compared with
      all elements in nums2.

    Related: Union of two sorted arrays.
    """

    # Function to find intersection of two sorted arrays
    def intersectionArray(
        self, nums1: List[int], nums2: List[int]
    ) -> List[int]:
        ans_list = []
        visited = [0] * len(nums2)
        i, j = 0, 0

        while i < len(nums1):
            while j < len(nums2):

                # If nums1[i] is equal to nums2[j] and nums2[j] is
                # not visited then add nums2[j] in ans.
                if nums1[i] == nums2[j] and visited[j] == 0:

                    ans_list.append(nums2[j])
                    # Mark as visited
                    visited[j] = 1

                    break
                # If nums2[j] is greater than nums1[i], break out of loop
                elif nums2[j] > nums1[i]:
                    break
                j += 1
            i += 1

    # Return the final ans
        return ans_list

# TC: O(MxN), where M is the length of nums1 and N is the length of nums2.
# SC: O(N), where N is size of nums2, extra space to store answer is not
#     considered.

# =====================================================
# Optimal:
# Approach: Two pointers: advance the smaller value or match both.
# Pattern: In sorted arrays, the smaller value cannot match later.


class Solution:
    """
    Steps:
    - Declare two pointers, i for iterating through nums1 and j for iterating
      through nums2, and set both to 0. Initialize a vector or list to hold the
      intersection results.
    - Use a while loop to continue the iteration as long as both pointers are
      within the bounds of their respective arrays.
    - If the elements at nums1[i] and nums2[j] are equal, add that element to
      the results and increment both pointers i and j by 1.
    - If nums1[i] is less than nums2[j], increment pointer i to check the next
      element in nums1.
    - If nums2[j] is less than nums1[i], increment pointer j to check the next
      element in nums2.
    - This process continues until either pointer exceeds the last index of its
      respective array. Finally, return the vector containing the intersection.

    Related: Union of two sorted arrays.
    """

    # Function to find intersection of two sorted arrays
    def intersectionArray(
        self, nums1: List[int], nums2: List[int]
    ) -> List[int]:
        # List to store the intersection elements
        ans = []

        # Pointers for nums1 and nums2
        i, j = 0, 0

        # Traverse both arrays using two pointers approach
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                i += 1
            elif nums2[j] < nums1[i]:
                j += 1
        # nums1[i] == nums2[j]
            else:
                ans.append(nums1[i])
                i += 1
                j += 1

        return ans

# TC: O(M+N), where M and N are the lengths of the given arrays.
#     This is because both the arrays are traversed once.
# SC: O(min(m, n)), extra space to store answer is not considered.
