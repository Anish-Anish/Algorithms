"""
Maximum Product Subarray in an Array

Given an integer array nums. Find the subarray with the largest product, and
return the product of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
    Input: nums = [4, 5, 3, 7, 1, 2]
    Output: 840
    Explanation:
        The largest product is given by the whole array itself

Example 2:
    Input: nums = [-5, 0, -2]
    Output: 0
    Explanation:
        The largest product is achieved with the following subarrays [0], [-5,
        0], [0, -2], [-5, 0, -2].

Constraints:
    1 <= nums.length <= 10^4
    -10 <= nums[i] <= 10
    -10^9 <= product of any prefix or suffix of nums <= 10^9
"""

# =====================================================
# Brute:
# Approach: Three nested loops: pick bounds and recompute the product.
# Pattern: For small n, evaluate each contiguous interval directly.


class SolutionBrute:
    """
    Steps:
    - Iterate in the array using i which runs from 0 to sizeOfArray - 1, it will
      basically identify the starting point of the subarrays.
    - Now run an inner loop using j from i+1 to sizeOfArray - 1, it will
      identify the ending point of the subarrays. Inside this loop, iterate
      again from i to j and multiply elements present in the chosen range.
    - Update the maximum product after each iteration and finally, return it.

    Related: Kadane's Algorithm.
    """

    # Function to find the maximum product subarray
    def maxProduct(self, nums):
        # Initialize result to minimum possible integer
        result = float('-inf')

        # Iterate through all subarrays
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                prod = 1

                # Calculate product of subarray
                for k in range(i, j + 1):
                    prod *= nums[k]

                # Update result with the maximum product found
                result = max(result, prod)

        # Return the maximum product found
        return result

# TC: O(N3) for using 3 nested loops for finding all possible subarrays and
#     their product. Here N is the size of the array.
# SC: O(1), as no additional space is used apart from the input array.

# =====================================================
# Better:
# Approach: Two nested loops with a running product for each start.
# Pattern: Extending an interval multiplies its product by just one value.


class SolutionBetter:
    """
    Steps:
    - Iterate in the array using i which starts from 0 and goes till sizeOfArray
      - 1. Now, iterate in array using an inner loop using j, which starts from
      i+1 and goes till sizeOfArray - 1. Initialize a variable prod to store
      product and max to store maximum product.
    - Inside this loop, multiply arr[j] to prod variable in each iteration and
      update the max variable each time. Finally, return max variable as an
      answer.

    Related: Kadane's Algorithm.
    """

    # Function to find maximum product subarray
    def maxProduct(self, nums):
        # Initialize result with first element of nums
        result = nums[0]

        # Iterate through each element
        # as a starting point of subarray
        for i in range(len(nums)):
            # Initialize p with nums[i]
            p = nums[i]

            # Iterate through subsequent elements
            # to form subarrays starting from nums[i]
            for j in range(i + 1, len(nums)):

                # Update result with the
                # max of current result and p
                result = max(result, p)

                # Update p by multiplying with nums[j]
                p *= nums[j]

            # Update result for subarray ending at nums[i]
            result = max(result, p)

        # Return maximum product subarray found
        return result

# TC: O(N2) for using 2 nested loops for finding all possible subarrays and
#     their product. Here N is the size of the array.
# SC: O(1) as no additional space is used apart from the input array.

# =====================================================
# Optimal:
# Approach: Prefix and suffix products with resets at zeros.
# Pattern: Zeros split runs; an odd negative count calls for trimming an end.


class Solution:
    """
    Steps:
    - Initialize a variable to store the maximum product result.
    - Maintain two running products: one for the prefix (left to right
      traversal) and one for the suffix (right to left traversal).
    - Iterate through the array:
    - If the running product becomes zero, reset it to one to start a new
      subarray.
    - Update the prefix product with the current element during the
      left-to-right traversal.
    - Update the suffix product with the current element during the
      right-to-left traversal.
    - At each step, compute the maximum product using the current prefix and
      suffix products.
    - Return the maximum product obtained after the traversal.

    Related: Kadane's Algorithm.
    """

    # Function to find the product of elements in maximum product subarray
    def maxProduct(self, nums):
        n = len(nums)

        ans = float('-inf') # to store the answer

        # Indices to store the prefix and suffix multiplication
        prefix, suffix = 1, 1

        # Iterate on the elements of the given array
        for i in range(n):

            # Resetting the prefix and suffix multiplication if they turn out to
            # be zero
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1

            # update the prefix and suffix multiplication
            prefix *= nums[i]
            suffix *= nums[n - i - 1]

            # store the maximum as the answer
            ans = max(ans, max(prefix, suffix))

        # return the result
        return ans

# TC: O(N), where N is the size of the array
#     Traversing the given array using single for loop takes linear time.
# SC: O(1), as only couple of variables are used.
