"""
Minimum days to make M bouquets

Given n roses and an array nums where nums[i] denotes that the 'ith' rose will
bloom on the nums[i]th day, only adjacent bloomed roses can be picked to make a
bouquet. Exactly k adjacent bloomed roses are required to make a single bouquet.
Find the minimum number of days required to make at least m bouquets, each
containing k roses. Return -1 if it is not possible.

Example 1:
    Input: n = 8, nums = [7, 7, 7, 7, 13, 11, 12, 7], m = 2, k = 3
    Output: 12
    Explanation:
        On the 12th the first 4 flowers and the last 3 flowers would have
        already bloomed. So, we can easily make 2 bouquets, one with the first 3
        and another with the last 3 flowers.

Example 2:
    Input: n = 5, nums = [1, 10, 3, 10, 2], m = 3, k = 2
    Output: -1
    Explanation:
        If we want to make 3 bouquets of 2 flowers each, we need at least 6
        flowers. But we are given only 5 flowers, so, we cannot make the
        bouquets.

Constraints:
    1 <= n <= 10^5
    1 <= nums[i] <= 10^9
    1 <= m <= 10^6
    1 <= k <= n

Worked example:
    1. For bloom days [1, 4, 2, 3], make two bouquets with two flowers each.
    2. On day 3 only the last two flowers are adjacent and bloomed. On day 4 all
       four qualify.

Source: https://takeuforward.org/practice/dsa/minimum-days-to-make-m-bouquets
"""

# =====================================================
# Linear Search:
# Approach: Try bloom days with a greedy adjacent-flower scan.
# Pattern: For a short date range, test days directly in increasing order.


class SolutionLinearSearch:
    """
    Steps:
    - Check whether enough flowers exist in total.
    - For each day, count complete bouquets from consecutive bloomed flowers.

    Related: Koko eating bananas.
    """

    # Function to check if it's possible to make
    # m bouquets with k flowers each on a given day
    def possible(self, nums, day, m, k):
        n = len(nums)

        # Count of flowers bloomed
        cnt = 0

        # Count of bouquets formed
        noOfB = 0

        # Count number of bouquets that can be formed
        for i in range(n):
            if nums[i] <= day:
                # Increment flower count
                cnt += 1
            else:
                # Calculate number of bouquets formed with flowers <= day
                noOfB += (cnt // k)

                # Reset flower count
                cnt = 0

        # Add remaining flowers as a bouquet
        noOfB += (cnt // k)

        # Return true if enough bouquets can be formed
        return noOfB >= m

    # Function to find the earliest day to
    # make m bouquets of k flowers each
    def roseGarden(self, n, nums, k, m):
        # Calculate the minimum number of flowers required
        val = m * k

        # Impossible case: not enough flowers to make m bouquets
        if val > n:
            return -1

        # Find maximum and minimum bloom days in the array
        mini = float('inf')
        maxi = float('-inf')
        for num in nums:
            mini = min(mini, num)
            maxi = max(maxi, num)

        # Linear search to find the earliest day to make m bouquets
        for i in range(mini, maxi + 1):
            if self.possible(nums, i, m, k):
                return i

        # Return -1 if no such day exists
        return -1

# TC: O(n * (max_day - min_day + 1)).
# SC: O(1).

# =====================================================
# Binary Search:
# Approach: Binary search on days with a greedy bouquet count.
# Pattern: Extra days only unlock flowers, so feasibility stays true.


class Solution:
    """
    Steps:
    - Try the middle day and count complete adjacent bouquets.
    - Search earlier if enough bouquets fit, or later if not.

    Related: Koko eating bananas.
    """

    # Function to check if it's possible to make
    # m bouquets with k flowers each on day
    def possible(self, nums, day, m, k):
        n = len(nums)

        # Count of flowers bloomed
        cnt = 0

        # Count of bouquets formed
        noOfB = 0

        # Count number of bouquets that can be formed
        for i in range(n):
            if nums[i] <= day:
                # Increment flower count
                cnt += 1
            else:
                # Calculate number of bouquets
                # formed with flowers <= day
                noOfB += (cnt // k)

                # Reset flower count
                cnt = 0

        # Add remaining flowers as a bouquet
        noOfB += (cnt // k)

        # Return true if enough
        # bouquets can be formed
        return noOfB >= m

    # Function to find the earliest day to
    # make m bouquets of k flowers each
    def roseGarden(self, n, nums, k, m):

        # Calculate the minimum
        # number of flowers required
        val = m * k

        # Impossible case: not enough
        # flowers to make m bouquets
        if val > n:
            return -1

        # Find maximum and minimum
        # bloom days in the array
        mini = float('inf')
        maxi = float('-inf')
        for num in nums:
            mini = min(mini, num)
            maxi = max(maxi, num)

        # Binary search to find the
        # earliest day to make m bouquets
        left = mini
        right = maxi
        ans = -1
        while left <= right:

            # Calculate the middle day
            mid = left + (right - left) // 2

            # Check if it's possible to
            # make m bouquets on day mid
            if self.possible(nums, mid, m, k):

                # Update the answer to mid
                ans = mid

                # Try for a smaller day
                right = mid - 1
            else:
                left = mid + 1

        # Return the earliest day or
        # -1 if no such day exists
        return ans

# TC: O(n log(max_day - min_day + 2)).
# SC: O(1).
