"""
Max Consecutive Ones III

Given a binary array nums and an integer k, flip at most k 0's.

Return the maximum number of consecutive 1's after performing the flipping
operation.

Example 1:
    Input: nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0] , k = 3
    Output: 10
    Explanation: The maximum number of consecutive 1's are obtained only if we
        flip the 0's present at position 3, 4, 5 (0 base indexing).
        The array after flipping becomes [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0].
        The number of consecutive 1's is 10.

Example 2:
    Input: nums = [0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1] , k = 3
    Output: 9
    Explanation: The underlines 1's are obtained by flipping 0's in the new
        array.
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1].
        The number of consecutive 1's is 9.

Constraints:
    1 <= nums.length <= 10^5
    0 <= nums[i] <= 1
    0 <= k <= nums.length

Worked example:
    1. For [1, 0, 0, 1, 1, 0, 1] and k = 1, the zeros at indices 1 and 2 cannot
       both fit.
    2. Move left until only one zero is allowed. At the end, indices 3 through 6
       give [1, 1, 0, 1].
    3. Flip its only zero to get four consecutive ones.

Source:
https://takeuforward.org/practice/dsa/max-consecutive-ones-iii
"""

# =====================================================
# Brute:
# Approach: Try every start and count zeros while extending.
# Pattern: The first window exceeding the flip budget ends that start's scan.


class SolutionBrute:
    """
    Steps:
    - Initialize the zero count for each starting position.
    - Expand until zeros exceed k, tracking the longest valid run.

    Related: Longest Repeating Character Replacement.
    """

    # Function to find the length of the
    # longest substring with at most k zeros
    def longestOnes(self, nums, k):
        # Length of the input array
        n = len(nums)

        # Maximum length of the substring
        maxLen = 0

        # Variable to count the number
        # of zeros in the current window
        zeros = 0

        # Iterate through all possible
        # starting points of the substring
        for i in range(n):
            zeros = 0

            # Expand the window from starting
            # point i to the end of the array
            for j in range(i, n):
                if nums[j] == 0:

                    # Increment zeros count
                    # when encountering a zero
                    zeros += 1

                # If zeros count is within the
                # allowed limit (k), update maxLen
                if zeros <= k:

                    # Calculate the length of substring
                    length = j - i + 1
                    maxLen = max(maxLen, length)
                else:
                    break

        # Return the maximum length
        return maxLen

# SC: O(1).

# =====================================================
# Better:
# Approach: Sliding window that shrinks until its zero count is valid.
# Pattern: A contiguous run is feasible when it contains at most k zeros.


class SolutionBetter:
    """
    Steps:
    - Add each rightmost value and count its zero if any.
    - Move left until zeros are within budget, then update the best length.

    Related: Longest Repeating Character Replacement.
    """

    # Function to find the length of the
    # longest substring with at most k zeros
    def longestOnes(self, nums, k):

        # Length of the input array
        n = len(nums)

        # Pointers for sliding window approach
        l, r = 0, 0

        # Variables to count zeros
        # and store maximum length
        zeros, maxLen = 0, 0

        # Iterate through the array
        # using sliding window approach
        while r < n:
            if nums[r] == 0:

                # Increment zeros count
                # when encountering a zero
                zeros += 1
            while zeros > k:
                if nums[l] == 0:

                    # Decrement zeros count
                    # when moving left pointer
                    zeros -= 1

                # Move left pointer to the
                # right to shrink the window
                l += 1

            # Calculate the length
            # of current substring
            length = r - l + 1

            # Update maxLen if the current
            # substring length is greater
            maxLen = max(maxLen, length)

            # Move right pointer
            # to expand the window
            r += 1

        # Return the maximum length
        return maxLen

# TC: O(2N).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Sliding window that moves left at most once per right step.
# Pattern: Slide at the same width until a window can beat the best.


class Solution:
    """
    Steps:
    - Add the new right endpoint and move left once if zeros exceed k.
    - Update the best only when the zero count fits the budget.

    Related: Longest Repeating Character Replacement.
    """

    # Function to find the length of the
    # longest substring with at most k zeros
    def longestOnes(self, nums, k):

        # Length of the input array
        n = len(nums)

        # Pointers for sliding window approach
        l, r = 0, 0

        # Variables to count zeros
        # and store maximum length
        zeros, maxLen = 0, 0

        # Iterate through the array
        # using sliding window approach
        while r < n:

            if nums[r] == 0:
                zeros += 1

            if zeros > k:
                if nums[l] == 0:

                    # Decrement zeros count
                    # when moving left pointer
                    zeros -= 1
                l += 1

            if zeros <= k:
                # Calculate the length
                # of current substring
                length = r - l + 1

                # Update maxLen if the current
                # substring length is greater
                maxLen = max(maxLen, length)

            r += 1

        # Return the maximum length
        return maxLen

# TC: O(N).
# SC: O(1).
