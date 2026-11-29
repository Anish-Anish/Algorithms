"""
Sum of Subarray Ranges

Given an integer array nums, determine the range of a subarray, defined as the
difference between the largest and smallest elements within the subarray.
Calculate and return the sum of all subarray ranges of nums.

A subarray is defined as a contiguous, non-empty sequence of elements within the
array.

Example 1:
    Input: nums = [1, 2, 3]
    Output: 4
    Explanation: The 6 subarrays of nums are the following:
        [1], range = largest - smallest = 1 - 1 = 0
        [2], range = 2 - 2 = 0
        [3], range = 3 - 3 = 0
        [1,2], range = 2 - 1 = 1
        [2,3], range = 3 - 2 = 1
        [1,2,3], range = 3 - 1 = 2
        So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.

Example 2:
    Input: nums = [1, 3, 3]
    Output: 4
    Explanation: The 6 subarrays of nums are the following:
        [1], range = largest - smallest = 1 - 1 = 0
        [3], range = 3 - 3 = 0
        [3], range = 3 - 3 = 0
        [1,3], range = 3 - 1 = 2
        [3,3], range = 3 - 3 = 0
        [1,3,3], range = 3 - 1 = 2
        So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.

Constraints:
    · 1 <= nums.length <= 1000
    · -10^9 <= nums[i] <= 10^9

Worked example:
    1. For [2, 1, 3], singleton ranges are zero.
    2. The pairs [2, 1] and [1, 3] contribute 1 and 2, and the full window
       contributes 2.
    3. The sum is 5.

Source:
https://takeuforward.org/practice/dsa/sum-of-subarray-ranges
"""

# =====================================================
# Brute:
# Approach: Enumerate windows and maintain both running extrema.
# Pattern: A range is the current maximum minus the current minimum.


class SolutionBrute:
    """
    Steps:
    - Reset extrema at each starting position.
    - Update both when extending right and accumulate their difference.

    Related: Sum of Subarray Minimums.
    """

    # Function to find the sum of
    # subarray ranges in each subarray
    def subArrayRanges(self, arr):

        # Size of array
        n = len(arr)

        # To store the sum
        total_sum = 0

        # Traverse on the array
        for i in range(n):

            # To store the smallest value of subarray
            smallest = arr[i]

            # To store the largest value of subarray
            largest = arr[i]

            # Nested loop to get all
            # subarrays starting from index i
            for j in range(i, n):

                # Update the smallest value
                smallest = min(smallest, arr[j])

                # Update the largest value
                largest = max(largest, arr[j])

                # Update the sum
                total_sum += (largest - smallest)

        # Return the computed sum
        return total_sum

# TC: O(N^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Use monotonic stacks to sum maxima and minima contributions.
# Pattern: Sum the maxima and subtract the sum of the minima.


class Solution:
    """
    Steps:
    - Find the left and right dominance boundaries for minima and maxima.
    - Use one strict boundary in each pair for equal values, then subtract the
      minima sum from the maxima sum.

    Related: Sum of Subarray Minimums.
    """

    # Function to find the indices of
    # next smaller elements
    def findNSE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Start traversing from the back
        for i in range(n - 1, -1, -1):

            # Get the current element
            currEle = arr[i]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the smaller element
            while st and arr[st[-1]] >= currEle:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else n

            # Push the index of current element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the indices of
    # next greater elements
    def findNGE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Start traversing from the back
        for i in range(n - 1, -1, -1):

            # Get the current element
            currEle = arr[i]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the greater element
            while st and arr[st[-1]] <= currEle:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else n

            # Push the index of current element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the indices of
    # previous smaller or equal elements
    def findPSEE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Traverse on the array
        for i in range(n):

            # Get the current element
            currEle = arr[i]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # elements are greater than the current element
            while st and arr[st[-1]] > currEle:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else -1

            # Push the index of current element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the indices of
    # previous greater or equal elements
    def findPGEE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Traverse on the array
        for i in range(n):

            # Get the current element
            currEle = arr[i]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # elements are smaller than the current element
            while st and arr[st[-1]] < currEle:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else -1

            # Push the index of current element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the sum of the
    # minimum value in each subarray
    def sumSubarrayMins(self, arr):

        nse = self.findNSE(arr)

        psee = self.findPSEE(arr)

        # Size of array
        n = len(arr)

        # To store the sum
        total_sum = 0

        # Traverse on the array
        for i in range(n):

            # Count of first type of subarrays
            left = i - psee[i]

            # Count of second type of subarrays
            right = nse[i] - i

            # Count of subarrays where
            # current element is minimum
            freq = left * right * 1

            # Contribution due to current element
            val = (freq * arr[i] * 1)

            # Updating the sum
            total_sum += val

        # Return the computed sum
        return total_sum

    # Function to find the sum of the
    # maximum value in each subarray
    def sumSubarrayMaxs(self, arr):

        nge = self.findNGE(arr)

        pgee = self.findPGEE(arr)

        # Size of array
        n = len(arr)

        # To store the sum
        total_sum = 0

        # Traverse on the array
        for i in range(n):

            # Count of first type of subarrays
            left = i - pgee[i]

            # Count of second type of subarrays
            right = nge[i] - i

            # Count of subarrays where
            # current element is maximum
            freq = left * right * 1

            # Contribution due to current element
            val = (freq * arr[i] * 1)

            # Updating the sum
            total_sum += val

        # Return the computed sum
        return total_sum

    # Function to find the sum of
    # subarray ranges in each subarray
    def subArrayRanges(self, arr):

        # Return the result
        return (self.sumSubarrayMaxs(arr) -
                self.sumSubarrayMins(arr))

# TC: O(N).
# SC: O(N).
