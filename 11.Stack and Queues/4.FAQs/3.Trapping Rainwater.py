"""
Trapping Rainwater

Given an array of non-negative integers, height representing the elevation of
ground. Calculate the amount of water that can be trapped after rain.

Example 1:
    Input: height= [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    Output: 6
    Explanation: As seen from the diagram 1+1+2+1+1=6 unit of water can be
        trapped

Example 2:
    Input: height= [4, 2, 0, 3, 2, 5]
    Output: 9
    Explanation: 2+4+1+2=9 unit of water can be trapped

Constraints:
    n == height.length
    1 <= n <= 10^5
    0 <= height[i] <= 10^5

Worked example:
    1. For heights [3, 0, 2, 0, 4], the end bars enclose the interior up to
       height 3.
    2. The three interior heights leave 3, 1, and 3 units of water above them.
    3. Return 7.

Source:
https://takeuforward.org/practice/dsa/trapping-rainwater
"""

from typing import List

# =====================================================
# Brute Force Approach:
# Approach: Precompute the highest bar on each side of every position.
# Pattern: The shorter of the two surrounding maxima sets the water level.


class SolutionBruteForceApproach:
    """
    Steps:
    - Build prefix and suffix maximum arrays.
    - For each index, add the positive difference between the lower maximum and
      its height.

    Related: Largest rectangle in a histogram.
    """

    # Function to find the prefix maximum array
    def findPrefixMax(self, arr, n):

        # To store the prefix maximum
        prefixMax = [0] * n

        # Initial configuration
        prefixMax[0] = arr[0]

        # Traverse the array
        for i in range(1, n):

            # Store the maximum till ith index
            prefixMax[i] = max(prefixMax[i-1], arr[i])

        # Return the prefix maximum array
        return prefixMax

    # Function to find the suffix maximum array
    def findSuffixMax(self, arr, n):

        # To store the suffix maximum
        suffixMax = [0] * n

        # Initial configuration
        suffixMax[n-1] = arr[n-1]

        # Traverse the array
        for i in range(n-2, -1, -1):

            # Store the maximum till ith index
            suffixMax[i] = max(suffixMax[i+1], arr[i])

        # Return the suffix maximum array
        return suffixMax

    # Function to get the trapped water
    def trap(self, height):

        n = len(height) # Size of array

        # To store the total trapped rainwater
        total = 0

        # Calculate prefix maximum array
        leftMax = self.findPrefixMax(height, n)

        # Calculate suffix maximum array
        rightMax = self.findSuffixMax(height, n)

        # Traverse the array
        for i in range(n):

            # If there are higher grounds
            # on both side to hold water
            if ( height[i] < leftMax[i] and
                 height[i] < rightMax[i] ):

                # Add up the water on top of current height
                total += ( min(leftMax[i], rightMax[i]) -
                           height[i] )

        # Return the result
        return total

# TC: O(N).
# SC: O(N).

# =====================================================
# Optimal Approach:
# Approach: Use two pointers and track each side's maximum.
# Pattern: The side with the shorter current boundary can be finalized first.


class Solution:
    """
    Steps:
    - Move inward from the shorter side.
    - Update that side's maximum and add the water above its current bar.

    Related: Largest rectangle in a histogram.
    """

    # Function to get the trapped water
    def trap(self, height):
        n = len(height)  # Size of array

        # To store the total trapped rainwater
        total = 0

        # To store the maximums on both sides
        leftMax = 0
        rightMax = 0

        # Left and Right pointers
        left = 0
        right = n - 1

        # Traverse from both ends
        while left < right:

            # If left height is smaller or equal
            if height[left] <= height[right]:

                # If water can be stored
                if leftMax > height[left]:

                    # Update total water
                    total += leftMax - height[left]

                # Else update maximum height on left
                else:
                    leftMax = height[left]

                # Shift left by 1
                left += 1

            # Else if right height is smaller
            else:

                # If water can be stored
                if rightMax > height[right]:

                    # Update total water
                    total += rightMax - height[right]

                # Else update maximum height on right
                else:
                    rightMax = height[right]

                # Shift right by 1
                right -= 1

        # Return the result
        return total

# TC: O(N).
# SC: O(1).
