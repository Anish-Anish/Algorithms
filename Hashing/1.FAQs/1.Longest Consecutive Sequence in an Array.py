"""
Longest Consecutive Sequence in an Array

Given an array nums of n integers.

Return the length of the longest sequence of consecutive integers. The integers
in this sequence can appear in any order.

Example 1:
    Input: nums = [100, 4, 200, 1, 3, 2]
    Output: 4
    Explanation:
        The longest sequence of consecutive elements in the array is [1, 2, 3,
        4], which has a length of 4. This sequence can be formed regardless of
        the initial order of the elements in the array.

Example 2:
    Input: nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    Output: 9
    Explanation:
        The longest sequence of consecutive elements in the array is [0, 1, 2,
        3, 4, 5, 6, 7, 8], which has a length of 9.

Constraints:
    1 <= nums.length <= 10^5
    -10^9 <= nums[i] <= 10^9

Worked example:
    1. Start with [100, 4, 200, 1, 3, 2]. Put the values in a hash set.
    2. Only 100, 200, and 1 can start a run because each lacks a predecessor.
    3. The runs at 100 and 200 stop immediately. From 1, find 2, 3, and 4.
    4. There is no 5, so the longest run has length 4.

Source:
https://takeuforward.org/practice/dsa/longest-consecutive-sequence-in-an-array
"""

# =====================================================
# Brute:
# Approach: Try each start and linearly search for successors.
# Pattern: For tiny inputs, check x + 1 directly to extend each run.


class SolutionBrute:
    """
    Steps:
    - Try every value as the start of a sequence.
    - Scan the array for each successive value until one is missing.
    - Keep the longest sequence length.

    Related: Find missing number.
    """

    # Helper function to perform linear search
    def linearSearch(self, nums, num):
        n = len(nums)
        # Traverse through the array
        for i in range(n):
            if nums[i] == num:
                return True
        return False

    def longestConsecutive(self, nums):
        # If the array is empty
        if len(nums) == 0:
            return 0
        n = len(nums)
        # Initialize the longest sequence length
        longest = 1

        # Iterate through each element in the array
        for i in range(n):
            # Current element
            x = nums[i]
            # Count of the current sequence
            cnt = 1

            # Search for consecutive numbers
            while self.linearSearch(nums, x + 1):
                # Move to the next number in the sequence
                x += 1
                # Increment the count of the sequence
                cnt += 1

            # Update the longest sequence length found so far
            longest = max(longest, cnt)
        return longest

# TC: O(n^3) worst case.
# SC: O(1).

# =====================================================
# Better:
# Approach: Sort, then scan while skipping duplicates.
# Pattern: Sorting brings consecutive values together for one pass.


class SolutionBetter:
    """
    Steps:
    - Sort the numbers to bring neighboring values together.
    - Extend a run across a difference of 1, skip duplicates, and restart at
      gaps.
    - Keep the longest run.

    Related: Find missing number.
    """

    def longestConsecutive(self, nums):
        n = len(nums)

        # Return 0 if array is empty
        if n == 0:
            return 0

        nums.sort()

        # Track last smaller element
        lastSmaller = float('-inf')
        # Count current sequence length
        cnt = 0
        # Track longest sequence length
        longest = 1

        for i in range(n):
            # If consecutive number exists
            if nums[i] - 1 == lastSmaller:
                # Increment sequence count
                cnt += 1
                # Update last smaller element
                lastSmaller = nums[i]
            # If consecutive number doesn't exist
            elif nums[i] != lastSmaller:
                # Reset count for new sequence
                cnt = 1
                # Update last smaller element
                lastSmaller = nums[i]
            # Update longest if needed
            longest = max(longest, cnt)
        return longest

# TC: O(n log n).
# SC: O(n) worst-case auxiliary space for Python's list sort.

# =====================================================
# Optimal:
# Approach: Hash set + expand only from sequence starts.
# Pattern: Start at x only when x - 1 is absent to avoid rescanning runs.


class Solution:
    """
    Steps:
    - Store each distinct number in a set.
    - Skip any number whose predecessor is also present.
    - From each remaining start, count consecutive successors.

    Related: Find missing number.
    """

    def longestConsecutive(self, nums):
        n = len(nums)
        # If the array is empty
        if n == 0:
            return 0

        # Initialize the longest sequence length
        longest = 1
        st = set()

        # Put all the array elements into the set
        for i in range(n):
            st.add(nums[i])

        # Traverse the set to find the longest sequence
        for it in st:
            # Check if 'it' is a starting number of a sequence
            if it - 1 not in st:
                # Initialize the count of the current sequence
                cnt = 1
                # Starting element of the sequence
                x = it

                # Find consecutive numbers in the set
                while x + 1 in st:
                    # Move to the next element in the sequence
                    x = x + 1
                    # Increment the count of the sequence
                    cnt = cnt + 1
                # Update the longest sequence length
                longest = max(longest, cnt)
        return longest

# TC: O(n) average case.
# SC: O(n).
