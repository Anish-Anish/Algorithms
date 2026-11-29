"""
Combination Sum

Provided with a goal integer target and an array of unique integers nums,
provide a list of all possible combinations of nums in which the selected
numbers add up to the target. The combinations can be returned in any order.

A number may be selected from nums an infinite number of times. There are two
distinct combinations if the frequency of at least one of the selected numbers
differs.

The test cases are created so that, for the given input, there are fewer than
150 possible combinations that add up to the target.

If there is no possible combination, then return an empty vector.

Example 1:
    Input: nums = [2, 3, 5, 4] , target = 7
    Output: [ [2, 2, 3], [2, 5] , [3, 4] ]
    Explanation:
        2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used
        multiple times.
        2 and 5 are candidates, and 2 + 5 = 7.
        3 and 4 are candidates, and 3 + 4 = 7.
        There are total three combinations.

Example 2:
    Input: nums = [2], target = 1
    Output: []
    Explanation:
        There is no way we can choose the candidates to sum up to target.

Constraints:
    1 <= candidates.length <= 30
    2 <= candidates[i] <= 40
    All elements of candidates are distinct.
    1 <= target <= 40

Worked example:
    1. For [2, 3, 6, 7] and target 7, taking 2 leaves 5 and keeps 2 available.
    2. Take 2 again, then 3, to get [2, 2, 3]. Taking 7 alone also works.

Source: https://takeuforward.org/practice/dsa/combination-sum
"""

# =====================================================
# Solution:
# Approach: Take-or-skip recursion that can reuse the taken index.
# Pattern: Stay at the same index when candidates can be reused.


class Solution:
    """
    Steps:
    - On a take, subtract the value and keep its index available.
    - On a skip, move to the preceding candidate.
    - Append the path when the remaining target is zero.

    Related: Combination Sum II.
    """

    # Recursive function to find all subsequences with the given target sum
    def func(self, v, i, sum, v2, ans):
        # Base case: if the sum is zero, add the current subsequence to the
        # result
        if sum == 0:
            ans.append(v2[:])
            return

        # Base case: if the sum becomes negative or no elements are left
        if sum < 0 or i < 0:
            return

        # Exclude the current element and move to the next
        self.func(v, i - 1, sum, v2, ans)

        # Include the current element in the subsequence
        v2.append(v[i])

        # Recursively call the function with the included element
        self.func(v, i, sum - v[i], v2, ans)

        # Backtrack by removing the last added element
        v2.pop()

    # Main function to find all unique combinations of candidates that sum to
    # the target
    def combinationSum(self, candidates, target):
        ans = []

        # Create a copy of the candidates list for easier manipulation
        v = candidates[:]

        # Start the recursive process
        self.func(v, len(v) - 1, target, [], ans)

        return ans

# TC: Exponential in the search depth.
# SC: O(n + target / min(nums)) stack and path, excluding output.
