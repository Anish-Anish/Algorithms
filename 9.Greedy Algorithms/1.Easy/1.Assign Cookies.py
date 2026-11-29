"""
Assign Cookies

Consider a scenario where a teacher wants to distribute cookies to students,
with each student receiving at most one cookie.

Given two arrays, student and cookie, the i-th value in the Student array
describes the minimum size of cookie that the ith student can be assigned. The
j-th value in the Cookie array represents the size of the j-th cookie. If
Cookie[j] >= Student[i], the j-th cookie can be assigned to the i-th student.

Maximize the number of students assigned with cookies and output the maximum
number.

Example 1:
    Input: student = [1, 2, 3] , cookie = [1, 1]
    Output: 1
    Explanation: You have 3 students and 2 cookies.
        The minimum size of cookies required for students are 1 , 2 ,3.
        You have 2 cookies both of size 1, So you can assign the cookie only to
        student having minimum cookie size 1.
        So your answer is 1.

Example 2:
    Input: student = [1, 2] , cookie = [1, 2, 3]
    Output: 2
    Explanation: You have 2 students and 3 cookies.
        The minimum size of cookies required for students are 1 , 2.
        You have 3 cookies and their sizes are big enough to assign cookies to
        all students.
        So your answer is 2.

Constraints:
    1 <= student.length <= 3*10^4
    0 <= cookie.length <= 3*10^4
    1 <= student[i] , cookie[j] <= 2^31 - 1

Worked example:
    1. Sort student = [2, 1, 4] and cookie = [3, 1, 2] to get [1, 2, 4] and [1,
       2, 3].
    2. Cookie 1 fits the first student and cookie 2 fits the second.
    3. Cookie 3 is too small for the remaining student, so the answer is 2.

Source:
https://takeuforward.org/practice/dsa/assign-cookies
"""

# =====================================================
# Solution:
# Approach: Sort both lists and match them with two pointers.
# Pattern: Give each student the smallest available cookie that fits.


class Solution:
    """
    Steps:
    - Sort the student requirements and cookie sizes.
    - Scan the cookies from smallest to largest and move to the next student
      after a match.

    Related: Lemonade Change.
    """

    def findMaximumCookieStudents(self, Student, Cookie):
        n = len(Student)
        m = len(Cookie)
        # Pointers
        l, r = 0, 0
        # Sorting of lists
        Student.sort()
        Cookie.sort()

        # Traverse through both lists
        while l < n and r < m:
            # If the current cookie can satisfy
            # the current student, move to the
            # next student
            if Cookie[r] >= Student[l]:
                l += 1
            # Move to next cookie
            r += 1
        # Return number of students
        return l

# TC: O(N logN + M logM + min(N, M)).
# SC: O(1).
