"""
Count Occurrences in a Sorted Array

You are given a sorted array of integers arr and an integer target. Your task is
to determine how many times target appears in arr.

Return the count of occurrences of target in the array.

Example 1:
    Input: arr = [0, 0, 1, 1, 1, 2, 3], target = 1
    Output: 3
    Explanation:
        The number 1 appears 3 times in the array.

Example 2:
    Input: arr = [5, 5, 5, 5, 5, 5], target = 5
    Output: 6
    Explanation:
        All elements in the array are 5, so the target appears 6 times.

Constraints:
    1 <= arr.length <= 10^6
    1 <= arr[i] <= 10^6
    1 <= target <= 10^6

Worked example:
    1. In [1, 2, 2, 2, 4], the first 2 is at index 1 and the last is at 3.
    2. The count is 3 - 1 + 1 = 3.

Source:
https://takeuforward.org/practice/dsa/count-occurrences-in-a-sorted-array
"""

# =====================================================
# Brute Force:
# Approach: Count exact matches in one scan.
# Pattern: A counter is enough if sorting need not be exploited.


class SolutionBruteForce:
    """
    Steps:
    - Visit every element and add one when it equals the target.
    - Return the number of hits.

    Related: First and last occurrence.
    """

    # Function to count occurrences
    def countOccurrences(self, arr, target):
        # Initialize count to zero
        count = 0
        # Loop through each number
        for num in arr:
            # Check if number equals target
            if num == target:
                # Increment the counter
                count += 1
        # Return the final count
        return count

# TC: O(n).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Binary search for the first and last matching indices.
# Pattern: Sorted duplicates form one contiguous block; count its width.


class Solution:
    """
    Steps:
    - Find the first and last target positions by continuing after a match.
    - Return last minus first plus one, or zero if absent.

    Related: First and last occurrence.
    """

    # Find first occurrence
    def firstOccurrence(self, arr, target):
        low = 0
        high = len(arr) - 1
        result = -1
        while low <= high:
            mid = low + (high - low) // 2
            # If target found, move left
            if arr[mid] == target:
                result = mid
                high = mid - 1
            # Search right if mid less than target
            elif arr[mid] < target:
                low = mid + 1
            # Search left if mid greater than target
            else:
                high = mid - 1
        return result

    # Find last occurrence
    def lastOccurrence(self, arr, target):
        low = 0
        high = len(arr) - 1
        result = -1
        while low <= high:
            mid = low + (high - low) // 2
            # If target found, move right
            if arr[mid] == target:
                result = mid
                low = mid + 1
            # Search right if mid less than target
            elif arr[mid] < target:
                low = mid + 1
            # Search left if mid greater than target
            else:
                high = mid - 1
        return result

    # Count total occurrences
    def countOccurrences(self, arr, target):
        first = self.firstOccurrence(arr, target)
        if first == -1:
            return 0
        last = self.lastOccurrence(arr, target)
        return last - first + 1

# TC: O(log n).
# SC: O(1).



# ---------------------------------

# we can also use the upper and lower bound 
# to find the count of occurrences of target in sorted array.
class Solution:

    def lowerBound(self, arr, target):
        low, high = 0, len(arr) - 1
        ans = len(arr)

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] >= target:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans

    def upperBound(self, arr, target):
        low, high = 0, len(arr) - 1
        ans = len(arr)

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] > target:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans

    def countOccurrences(self, arr, target):

        first = self.lowerBound(arr, target)
        last = self.upperBound(arr, target)

        return last - first

# ---------------------------------
#  for 3rd question also we can use upper and lower bound