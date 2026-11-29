"""
Number of Greater Elements to the Right

You are given an integer array arr[] of length n and an array of queries
indices[] containing positions in arr.

For each query i, determine the number of elements in arr that are strictly
greater than arr[indices[i]] and appear to its right (after position
indices[i]).

Return an array of answers where the j-th value corresponds to the result for
indices[j].

Example 1:
    Input: arr = [3, 4, 2, 7, 5, 8, 10, 6], indices = [0, 5]
    Output: [6, 1]
    Explanation:
        For index 0 -> arr[0] = 3, elements greater than 3 to its right are [4,
        7, 5, 8, 10, 6] -> count = 6.
        For index 5 -> arr[5] = 8, greater elements to the right are [10] ->
        count = 1.

Example 2:
    Input: arr = [1, 2, 3, 4, 1], indices = [0, 3]
    Output: [3, 0]
    Explanation:
        For index 0 -> arr[0] = 1, greater elements to the right are [2, 3, 4]
        -> count = 3.
        For index 3 -> arr[3] = 4, no elements greater than 4 exist to the right
        -> count = 0.

Constraints:
    1 <= n <= 10^4
    1 <= arr[i] <= 10^5
    1 <= queries <= 100
    0 <= indices[i] <= n - 1

Worked example:
    1. For arr = [4, 1, 6, 2, 7] and indices [0, 3, 3], the suffix after
       position 0 has two values greater than 4.
    2. After index 3, only 7 remains and it is greater than 2.
    3. Repeat that result for the repeated query. Return [2, 1, 1].

Source:
https://takeuforward.org/practice/dsa/number-of-greater-elements-to-the-right
"""

# =====================================================
# Solution:
# Approach: Scan the suffix once for each requested index.
# Pattern: A query asks for all strictly greater values across its suffix.


class Solution:
    """
    Steps:
    - Read the value at each requested position.
    - Count larger values after it and append the count in query order.

    Related: Next Greater Element.
    """

    def count_NGE(self, arr, indices):
        # list for storing results
        ans = []

        # iterate over each query index
        for idx in indices:
            # element at that index
            x = arr[idx]
            # count of greater elements
            cnt = 0

            # scan the right side
            for j in range(idx + 1, len(arr)):
                # if strictly greater
                if arr[j] > x:
                    cnt += 1

            # append answer
            ans.append(cnt)

        # return final result
        return ans

# TC: O(Q × N).
# SC: O(1).
