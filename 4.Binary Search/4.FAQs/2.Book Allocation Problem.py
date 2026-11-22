"""
Book Allocation Problem

Given an array nums of n integers, where nums[i] represents the number of pages
in the i-th book, and an integer m representing the number of students, allocate
all the books to the students so that each student gets at least one book, each
book is allocated to only one student, and the allocation is contiguous.

Allocate the books to m students in such a way that the maximum number of pages
assigned to a student is minimized. If the allocation of books is not possible,
return -1.

Example 1:
    Input: nums = [12, 34, 67, 90], m=2
    Output: 113
    Explanation:
        The allocation of books will be 12, 34, 67 | 90. One student will get
        the first 3 books and the other will get the last one.

Example 2:
    Input: nums = [25, 46, 28, 49, 24], m=4
    Output: 71
    Explanation:
        The allocation of books will be 25, 46 | 28 | 49 | 24.

Constraints:
    1 <= n, m <= 10^4
    1 <= nums[i] <= 10^5

Worked example:
    1. For [12, 34, 67, 90] and two students, cap 112 forces three groups.
    2. Cap 113 fits [12, 34, 67] and [90], so the smallest feasible cap is 113.

Source: https://takeuforward.org/practice/dsa/book-allocation-problem
"""

# =====================================================
# Linear Search:
# Approach: Scan page caps with greedy contiguous book assignments.
# Pattern: Small cap ranges allow direct testing from lowest upward.


class SolutionLinearSearch:
    """
    Steps:
    - Test caps from the largest book through the total page count.
    - For each cap, greedily count students and return the first feasible cap.

    Related: Capacity to Ship Packages Within D Days.
    """

    # Function to count the number of
    # students required given the maximum
    # pages each student can read
    def countStudents(self, nums, pages):
        # Size of array
        n = len(nums)

        students = 1
        pagesStudent = 0

        for i in range(n):
            if pagesStudent + nums[i] <= pages:
                # Add pages to current student
                pagesStudent += nums[i]
            else:
                # Add pages to next student
                students += 1
                pagesStudent = nums[i]

        return students

    # Function to allocate the book to ‘m’
    # students such that the maximum number
    # of pages assigned to a student is minimum
    def findPages(self, nums, m):
        n = len(nums)

        # Book allocation impossible
        if m > n:
            return -1

        # Calculate the range for binary search
        low = max(nums)
        high = sum(nums)

        # Linear search for minimum maximum pages
        for pages in range(low, high + 1):
            if self.countStudents(nums, pages) <= m:
                return pages

        return low

# TC: O(n * capacity range).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Binary search on max pages per student with a greedy check.
# Pattern: Raising the cap cannot increase the required students.


class Solution:
    """
    Steps:
    - Try a page cap and greedily start a new student only when needed.
    - Seek the smallest cap within the student limit.

    Related: Capacity to Ship Packages Within D Days.
    """

    # Function to count the number of
    # students required given the maximum
    # pages each student can read
    def countStudents(self, nums, pages):
        # Size of array
        n = len(nums)

        students = 1
        pagesStudent = 0

        for i in range(n):
            if pagesStudent + nums[i] <= pages:
                # Add pages to current student
                pagesStudent += nums[i]
            else:
                # Add pages to next student
                students += 1
                pagesStudent = nums[i]

        return students

    # Function to allocate the book to ‘m’
    # students such that the maximum number
    # of pages assigned to a student is minimum
    def findPages(self, nums, m):
        n = len(nums)

        # Book allocation impossible
        if m > n:
            return -1

        # Calculate the range for binary search
        low = max(nums)
        high = sum(nums)

        # Binary search for minimum maximum pages
        while low <= high:
            mid = (low + high) // 2
            students = self.countStudents(nums, mid)
            if students > m:
                low = mid + 1
            else:
                high = mid - 1

        return low

# TC: O(n log(capacity range + 1)).
# SC: O(1).
