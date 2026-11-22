"""
Left Rotate Array by K Places

Given an integer array nums and a non-negative integer k, rotate the array to
the left by k steps.

Example 1:
    Input: nums = [1, 2, 3, 4, 5, 6], k = 2
    Output: nums = [3, 4, 5, 6, 1, 2]
    Explanation:
        rotate 1 step to the left: [2, 3, 4, 5, 6, 1]
        rotate 2 steps to the left: [3, 4, 5, 6, 1, 2]

Example 2:
    Input: nums = [3, 4, 1, 5, 3, -5], k = 8
    Output: nums = [1, 5, 3, -5, 3, 4]
    Explanation:
        rotate 1 step to the left: [4, 1, 5, 3, -5, 3]
        rotate 2 steps to the left: [1, 5, 3, -5, 3, 4]
        rotate 3 steps to the left: [5, 3, -5, 3, 4, 1]
        rotate 4 steps to the left: [3, -5, 3, 4, 1, 5]
        rotate 5 steps to the left: [-5, 3, 4, 1, 5, 3]
        rotate 6 steps to the left: [3, 4, 1, 5, 3, -5]
        rotate 7 steps to the left: [4, 1, 5, 3, -5, 3]
        rotate 8 steps to the left: [1, 5, 3, -5, 3, 4]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    0 <= k <= 10^5
"""

# =====================================================
# Brute:
# Approach: Temporary prefix buffer, left shift, then copy back.
# Pattern: Save the prefix when shifting would overwrite it.


class SolutionBrute:
    """
    Steps:
    - First, calculate the effective number of rotations by taking the modulo of
      K with the array size to avoid unnecessary rotations.
    - Create a temporary array to store the first K elements of the array.
    - Shift the remaining (N - K) elements of the array to the front.
    - Copy the stored K elements from the temporary array to the end of the
      array.
    - The array is now rotated to the left by K places.

    Related: Left Rotate Array by One and Next Permutation.
    """

    # Function to rotate the array to the left by k positions
    def rotateArray(self, nums, k):
        n = len(nums)  # Size of array
        k = k % n  # To avoid unnecessary rotations

        temp = []

        # Store first k elements in a temporary array
        for i in range(k):
            temp.append(nums[i])

        # Shift n-k elements of given array to the front
        for i in range(k, n):
            nums[i - k] = nums[i]

        # Copy back the k elements at the end
        for i in range(k):
            nums[n - k + i] = temp[i]

# TC: O(N), where N is the length of the array.
#     Three loops are used taking K, N-K, and K iterations respectively
#     contributing to O(N+K). However, K can be N-1 in the worst case boiling
#     down the time complexity as O(N).
# SC: O(K), due to the temporary list created to copy the K elements.



# =====================================================
# Optimal:
# Approach: Three reversals using two pointers.
# Pattern: Use reversals to exchange two blocks without a buffer.


class Solution:
    """
    Steps:
    - Reverse the first k elements of the array.
    - On reversing the first k elements, you are essentially reversing the order
      of the elements that will be moved to the back of the array. This prepares
      them to be placed at the end after the rotation.
    - Reverse the last N - K elements of the array.
    - Reversing the remaining elements (from position k to the end of the array)
      ensures that these elements maintain their relative order after the
      rotation. They will come before the first k elements in the final
      arrangement.
    - Reverse the entire array.
    - Finally, on reversal of the entire array, it combines the two previously
      reversed sections into the correct order. The first k elements (which were
      reversed first) are now at the end, and the last n-k elements (which were
      reversed second) are at the front, effectively achieving the left
      rotation.

    Related: Left Rotate Array by One and Next Permutation.
    """

    # Function to reverse the array between start and end
    def reverseArray(self, nums, start, end):
        while start < end:
            temp = nums[start]
            nums[start] = nums[end]
            nums[end] = temp
            start += 1
            end -= 1

    # Function to rotate the array to the left by k positions
    def rotateArray(self, nums, k):
        n = len(nums)  # Size of array
        k = k % n  # To avoid unnecessary rotations

        # Reverse the first k elements
        self.reverseArray(nums, 0, k - 1)

        # Reverse the last n-k elements
        self.reverseArray(nums, k, n - 1)

        # Reverse the entire array
        self.reverseArray(nums, 0, n - 1)

# TC: O(N), where N is the size of the array
#     As three reversals are performed taking O(k), O(N-k) and O(N) time
#     respectively.
# SC: O(1), as no extra space is used .
