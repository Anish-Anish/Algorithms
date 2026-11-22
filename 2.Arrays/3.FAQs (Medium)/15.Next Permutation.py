"""
Next Permutation

A permutation of an array of integers is an arrangement of its members into a
sequence or linear order.

For example, for arr = [1,2,3], the following are all the permutations of arr:

[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1].

The next permutation of an array of integers is the next lexicographically
greater permutation of its integers.

More formally, if all the permutations of the array are sorted in
lexicographical order, then the next permutation of that array is the
permutation that follows it in the sorted order.

If such arrangement is not possible (i.e., the array is the last permutation),
then rearrange it to the lowest possible order (i.e., sorted in ascending
order).

You must rearrange the numbers in-place and use only constant extra memory.

Example 1:
    Input: nums = [1,2,3]
    Output: [1,3,2]
    Explanation:
        The next permutation of [1,2,3] is [1,3,2].

Example 2:
    Input: nums = [3,2,1]
    Output: [1,2,3]
    Explanation:
        [3,2,1] is the last permutation. So we return the first: [1,2,3].

Constraints:
    1 <= nums.length <= 100
    0 <= nums[i] <= 100
"""

from typing import List

# =====================================================
# Brute:
# Approach: Backtrack to generate permutations, then sort and scan.
# Pattern: Factorial enumeration is a baseline for tiny distinct inputs.


class SolutionBrute:
    """
    Steps:
    - Generate all permutations of the given array using backtracking.
    - Store each permutation in a result list after exploring all positions by
      swapping elements recursively.
    - Sort the list of all permutations in lexicographical order.
    - Find the current permutation's index using linear search.
    - If the current permutation is the last in order, return the first
      permutation.
    - Otherwise, return the next permutation from the sorted list.

    Related: Left Rotate Array by K Places.
    """

    # Function to get the next permutation of given array
    def nextPermutation(self, nums: List[int]) -> None:
        # Get all the Permutations
        ans = self.getAllPermutations(nums)

        index = -1  # Current permutation index

        # Perform a linear search to get the
        # permutation of current permutation
        for i in range(len(ans)):
            if list(nums) == ans[i]:
                index = i
                break

        # Store the next permutation in-place
        next_perm = ans[0] if index == len(ans) - 1 else ans[index + 1]
        for i in range(len(nums)):
            nums[i] = next_perm[i]

        return

    # Function to generate all permutations of
    # the given array in sorted order
    def getAllPermutations(self, nums: List[int]) -> List[List[int]]:
        ans = []  # To store the permutation

        # Recursive Helper function call
        self.helperFunc(0, nums, ans)

        ans.sort()  # Sort the permutations
        return ans  # Return the result

    # Helper function to get all the permutations of the given array
    def helperFunc(
        self, ind: int, nums: List[int], ans: List[List[int]]
    ) -> None:

        # Base case
        if ind == len(nums):
            # Add the permutation to the answer
            ans.append(nums[:])
            return

        # Traverse the array
        for i in range(ind, len(nums)):
            nums[ind], nums[i] = nums[i], nums[ind]  # Swap-In

            # Recursively call the helper function
            self.helperFunc(ind + 1, nums, ans)

            nums[ind], nums[i] = nums[i], nums[ind]  # Swap-Out

        return

# TC: O(N × N! × log(N!)) The code generates all possible permutations of the
#     array, which takes O(N × N!) time because there are N! permutations and
#     each permutation has length N. After that, all permutations are sorted,
#     which takes O(N × N! × log(N!)) time due to lexicographical comparison of
#     vectors.
# SC: O(N × N!) All permutations are stored in a 2D vector, requiring O(N × N!)
#     space. The recursion stack uses O(N) additional space.
#     Note
#     Note that for C++ users, there is an STL function available to find the
#     next permutation of the given array.
#     The function next_permutation() from the <algorithm> header modifies the
#     array in-place to the next lexicographical permutation. If the array is
#     already the highest permutation, it rearranges it to the lowest possible
#     order (i.e., sorted in ascending order). This function runs in O(N) time
#     and is the most efficient way to solve this problem in C++.

# =====================================================
# Optimal:
# Approach: Find the rightmost ascent, swap, then reverse its suffix.
# Pattern: Change the latest possible position for the smallest increase.


class Solution:
    """
    Steps:
    - Start from the end of the array.
    - Find the first index where a smaller number is followed by a larger one.
    - If no such index is found, the array is the last permutation.
    - In that case, reverse the entire array and return.
    - Otherwise, find the first number from the end that is greater than the
      number at the found index.
    - Swap these two numbers.
    - Reverse the subarray after the swapped index.
    - This gives the next lexicographically greater permutation.

    Related: Left Rotate Array by K Places.
    """

    # Function to get the next permutation of given array
    def nextPermutation(self, nums):
        n = len(nums)  # Size of the given array

        # To store the index of the first smaller element from right
        ind = -1

        # Find the first index from the end where nums[i] < nums[i+1]
        for i in range(n-2, -1, -1):
            if nums[i] < nums[i+1]:
                ind = i
                break

        # If no such index exists, array is in descending order
        # So, reverse it to get the smallest permutation
        if ind == -1:
            nums.reverse()
            return

        # Find the element just greater than nums[ind] from the end
        for i in range(n-1, ind, -1):
            if nums[i] > nums[ind]:
                nums[i], nums[ind] = nums[ind], nums[i]  # Swap with nums[ind]
                break

        # Reverse the right half to get the next smallest permutation
        nums[ind+1:] = reversed(nums[ind+1:])
        return

# TC: O(N), where N is the size of the input array.
#     Finding the pivot takes O(N) time. Finding the next greater element also
#     takes O(N) in the worst case. And, reversing the subarray takes O(N). All
#     this adds up to a total of O(N) time complexity.
# SC: O(1), as the modification is done in-place and no extra data structure was
#     used apart from a few variables.
