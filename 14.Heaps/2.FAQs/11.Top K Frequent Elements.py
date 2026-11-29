"""
Top K Frequent Elements

Given an integer array nums and an integer k, return any order list of the k
most frequent elements in nums.

Your solution must run in better than O(n log n) time, where n = nums.length.

Example 1:
    Input: nums = [1,1,1,2,2,3], k = 2
    Output: [1,2]
    Explanation: 1 appears 3 times, 2 appears 2 times, 3 appears once.
        The two most-frequent elements are 1 and 2.

Example 2:
    Input: nums = [4,4,6,6,7], k = 2
    Output: [4,6]
    Explanation: 4 and 6 both occur twice (highest), 7 occurs once.

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    1 <= k <= number of distinct elements in nums
    The answer is guaranteed to be unique.

Worked example:
    1. In [4, 4, 3, 3, 3, 2], count frequencies 2, 3, and 1 for 4, 3, and 2.
    2. For k = 2 the selected values are 3 and 4.

Source:
https://takeuforward.org/practice/dsa/top-k-frequent-elements
"""

# =====================================================
# Brute Force:
# Approach: Sort and scan candidates.
# Pattern: Sorting can group values or establish priority.


class SolutionBruteForce:
    """
    Steps:
    - Use a HashMap (or dictionary) to store frequency of each number.
    - Convert the map entries into a list of (number, frequency) pairs.
    - Sort this list in descending order based on frequency.

    Related: Find Median from Data Stream.
    """

    def topKFrequent(self, nums, k):
        from collections import Counter
        freq = Counter(nums)
        sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        return [item[0] for item in sorted_items[:k]]

# TC: O(n log n).
# SC: O(n).

# =====================================================
# Optimal:
# Approach: Count frequencies and retain the k most frequent keys.
# Pattern: Separate value counts from the ordering of the distinct keys.


class Solution:
    """
    Steps:
    - Use a HashMap (or dictionary) to store frequency of each number.
    - Convert the map entries into a list of (number, frequency) pairs.
    - Sort this list in descending order based on frequency.

    Related: Find Median from Data Stream.
    """

    def topKFrequent(self, nums, k):
        from collections import Counter
        freq = Counter(nums)
        sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        return [item[0] for item in sorted_items[:k]]

# TC: O(n log n).
# SC: O(n).
