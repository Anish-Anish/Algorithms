"""
First and last occurrence

Given an array of integers nums sorted in non-decreasing order, find the
starting and ending position of a given target value. If the target is not found
in the array, return [-1, -1].

Example 1:
    Input: nums = [5, 7, 7, 8, 8, 10], target = 8
    Output: [3, 4]
    Explanation:
        The target is 8, and it appears in the array at indices 3 and 4, so the
        output is [3,4]

Example 2:
    Input: nums = [5, 7, 7, 8, 8, 10], target = 6
    Output: [-1, -1]
        Expalantion: The target is 6, which is not present in the array.
        Therefore, the output is [-1, -1].

Constraints:
    0 <= nums.length <= 10^5
    -10^9 <= nums[i] <= 10^9
    nums is a non-decreasing array.
    -10^9 <= target <= 10^9

Worked example:
    1. In [1, 2, 2, 2, 4], a match at index 2 can be extended in both
       directions.
    2. The first match is at 1 and the last at 3, giving [1, 3].

Source: https://takeuforward.org/practice/dsa/first-and-last-occurrence
"""

# =====================================================
# Linear Search:
# Approach: One scan tracking the first and last matching indices.
# Pattern: For small inputs, a sweep can record both ends together.


class SolutionLinearSearch:
    """
    Steps:
    - Record the index of the first match once.
    - Update the last index for every hit and return both positions.

    Related: Count Occurrences in a Sorted Array.
    """

    def searchRange(self, nums, target):
        # Initialize variables to store first and last occurrences
        first, last = -1, -1

        # Iterate through the array
        for i in range(len(nums)):
            # Check if current element is the target
            if nums[i] == target:
                if first == -1:
                    first = i
                last = i

        # Return the results as a list
        return [first, last]

# TC: O(n).
# SC: O(1).

# =====================================================
# Using Bounds:
# Approach: Find the lower and upper bounds of the target.
# Pattern: An equal-value block spans lower bound through upper bound minus 1.


class SolutionUsingBounds:
    """
    Steps:
    - Find the first value >= target and verify it is a match.
    - Find the first value > target and subtract one for the last hit.

    Related: Count Occurrences in a Sorted Array.
    """

    def lowerBound(self, nums, target):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # If the middle element is greater than
            # or equal to the target element update
            # the answer as mid and eliminate the right half
            if nums[mid] >= target:
                ans = mid
                high = mid - 1

            # If the middle element is smaller than
            # the target element then we eliminate
            # the left half
            else:
                low = mid + 1

        return ans

    def upperBound(self, nums, target):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # If the middle element is greater than
            # the target element update the answer
            # as mid and eliminate the right half
            if nums[mid] > target:
                ans = mid
                high = mid - 1

            # If the middle element is greater than
            # or equal to the target element
            # eliminate the right half
            else:
                low = mid + 1

        return ans

    def searchRange(self, nums, target):

        # Function call to find the first occurrence (lower bound)
        firstOcc = self.lowerBound(nums, target)

        # Check if the target is present in the array or not
        if firstOcc == len(nums) or nums[firstOcc] != target:
            return [-1, -1]

        # Function call to find the last occurrence (upper bound)
        lastOcc = self.upperBound(nums, target) - 1

        return [firstOcc, lastOcc]

# TC: O(log n).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Two directed binary searches for the extreme hits.
# Pattern: On a match, keep searching toward the desired boundary.


class Solution:
    """
    Steps:
    - Save a matching midpoint and move left to find the first hit.
    - Repeat while moving right on matches to find the last hit.

    Related: Count Occurrences in a Sorted Array.
    """

    # Function to find the first occurrence of the target
    def firstOccurrence(self, nums, target):
        low, high = 0, len(nums) - 1
        first = -1

        # Applying Binary Search Algorithm
        while low <= high:
            mid = low + (high - low) // 2

            # If the target element is found, we
            # update the first variable to mid and
            # eliminate the right half to look for
            # more smaller index where target is present
            if nums[mid] == target:
                first = mid
                high = mid - 1

            # If middle element is smaller,
            # we eliminate the left half
            elif nums[mid] < target:
                low = mid + 1

            # If middle element is greater,
            # we eliminate the right half
            else:
                high = mid - 1

        return first

    # Function to find the last occurrence of the target
    def lastOccurrence(self, nums, target):
        low, high = 0, len(nums) - 1
        last = -1

        # Applying Binary Search Algorithm
        while low <= high:
            mid = low + (high - low) // 2

            # If the target element is found, we
            # update the last variable to mid and
            # eliminate the left half to look for
            # more greater index where target is present
            if nums[mid] == target:
                last = mid
                low = mid + 1

            # If middle element is smaller,
            # we eliminate the left half
            elif nums[mid] < target:
                low = mid + 1

            # If middle element is greater,
            # we eliminate the right half
            else:
                high = mid - 1

        return last

    # Function to find the first and last occurrences of the target
    def searchRange(self, nums, target):

        # Function call to find the first occurence of target
        first = self.firstOccurrence(nums, target)

        # If the target is not present in the array
        if first == -1:
            return [-1, -1]

        # Function call to find the last occurence of target
        last = self.lastOccurrence(nums, target)

        return [first, last]

# TC: O(log n).
# SC: O(1).
