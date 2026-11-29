"""
Sum of Subarray Minimums

Given an array of integers arr of size n, calculate the sum of the minimum value
in each (contiguous) subarray of arr. Since the result may be large, return the
answer modulo 10^9 +7.

Example 1:
    Input: arr = [3, 1, 2, 5]
    Output: 18
    Explanation: The minimum of subarrays: [3], [1], [2], [5], [3, 1], [1, 2],
        [2, 5], [3, 1, 2], [1, 2, 5], [3, 1, 2, 5] are 3, 1, 2, 5, 1, 1, 2, 1,
        1, 1 respectively and their sum is 18.

Example 2:
    Input: arr = [2, 3, 1]
    Output: 10
    Explanation: The minimum of subarrays: [2], [3], [1], [2,3], [3,1], [2,3,1]
        are 2, 3, 1, 2, 1, 1 respectively and their sum is 10.

Constraints:
    1 <= arr.length <= 10^5
    1 <= arr[i] <= 10^6

Worked example:
    1. For [2, 1, 2], the singleton minima sum to 5.
    2. Both length-two subarrays have minimum 1, as does the full subarray.
    3. The total is 5 + 2 + 1 = 8.

Source:
https://takeuforward.org/practice/dsa/sum-of-subarray-minimums
"""

# =====================================================
# Brute:
# Approach: Enumerate every start and carry the running minimum.
# Pattern: One comparison updates the minimum when a window grows.


class SolutionBrute:
    """
    Steps:
    - Start a running minimum for each left endpoint.
    - Extend right, update the minimum, and add it to the total modulo 10^9 + 7.

    Related: Sum of Subarray Ranges.
    """

    def sumSubarrayMins(self, arr):

        # Size of array
        n = len(arr)

        mod = int(1e9 + 7)  # Mod value

        # To store the sum
        total_sum = 0

        # Traverse on the array
        for i in range(n):

            # To store the minimum of subarray
            mini = arr[i]

            # Nested loop to get all
            # subarrays starting from index i
            for j in range(i, n):

                # Update the minimum value
                mini = min(mini, arr[j])

                # Update the sum
                total_sum = (total_sum + mini) % mod

        # Return the computed sum
        return total_sum

# TC: O(N^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Count contributions using previous and next smaller boundaries.
# Pattern: Each start and end inside the bounds adds one contribution.


class Solution:
    """
    Steps:
    - Find the previous smaller-or-equal and next strictly smaller bounds.
    - Multiply the two endpoint counts by the value. The asymmetric ties prevent
      double counting.

    Related: Sum of Subarray Ranges.
    """

    # Function to find the indices
    # of next smaller elements
    def findNSE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack
        st = []

        # Start traversing from the back
        for i in range(n - 1, -1, -1):

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the smaller element
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else n

            # Push the index of current
            # element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the indices of
    # previous smaller or equal elements
    def findPSE(self, arr):

        # Size of array
        n = len(arr)

        # To store the answer
        ans = [0] * n

        # Stack

        st = []

        # Traverse on the array
        for i in range(n):

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # elements are greater than the current element
            while st and arr[st[-1]] > arr[i]:
                st.pop()

            # Update the answer
            ans[i] = st[-1] if st else -1

            # Push the index of current
            # element in the stack
            st.append(i)

        # Return the answer
        return ans

    # Function to find the sum of the
    # minimum value in each subarray
    def sumSubarrayMins(self, arr):

        nse = self.findNSE(arr)
        pse = self.findPSE(arr)

        # Size of array
        n = len(arr)

        mod = int(1e9 + 7)  # Mod value

        # To store the sum
        total_sum = 0

        # Traverse on the array
        for i in range(n):

            # Count of first type of subarrays
            left = i - pse[i]

            # Count of second type of subarrays
            right = nse[i] - i

            # Count of subarrays where
            # current element is minimum
            freq = left * right * 1

            # Contribution due to current element
            val = (freq * arr[i]) % mod

            # Updating the sum
            total_sum = (total_sum + val) % mod

        # Return the computed sum
        return total_sum

# TC: O(N).
# SC: O(N).
