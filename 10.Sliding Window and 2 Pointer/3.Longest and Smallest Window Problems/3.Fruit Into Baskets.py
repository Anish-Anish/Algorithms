"""
Fruit Into Baskets

There is only one row of fruit trees on the farm, oriented left to right. An
integer array called fruits represents the trees, where fruits[i] denotes the
kind of fruit produced by the ith tree.

The goal is to gather as much fruit as possible, adhering to the owner's
stringent rules:

1) There are two baskets available, and each basket can only contain one kind of
fruit. The quantity of fruit each basket can contain is unlimited.

2) Start at any tree, but as you proceed to the right, select exactly one fruit
from each tree, including the starting tree. One of the baskets must hold the
harvested fruits.

3) Once reaching a tree with fruit that cannot fit into any basket, stop.

Return the maximum number of fruits that can be picked.

Example 1:
    Input: fruits = [1, 2, 1]
    Output: 3
    Explanation: We will start from first tree.
        The first tree produces the fruit of kind '1' and we will put that in
        the first basket.
        The second tree produces the fruit of kind '2' and we will put that in
        the second basket.
        The third tree produces the fruit of kind '1' and we have first basket
        that is already holding fruit of kind '1'. So we will put it in first
        basket.
        Hence we were able to collect total of 3 fruits.

Example 2:
    Input: fruits = [1, 2, 3, 2, 2]
    Output: 4
    Explanation: we will start from second tree.
        The first basket contains fruits from second , fourth and fifth.
        The second basket will contain fruit from third tree.
        Hence we collected total of 4 fruits.

Constraints:
    1 <= fruits.length <= 10^5
    0 <= fruits[i] < fruits.length

Worked example:
    1. For fruits = [1, 2, 1, 3, 3, 2, 2], the first three fruits use types 1
       and 2.
    2. Adding a 3 makes three types. The longest later window with at most two
       types is [3, 3, 2, 2].
    3. The most fruit you can pick is 4.

Source:
https://takeuforward.org/practice/dsa/fruit-into-baskets
"""

# =====================================================
# Brute:
# Approach: Extend every start with a set of fruit types.
# Pattern: Seeing a third fruit type rules out any longer range from that start.


class SolutionBrute:
    """
    Steps:
    - Reset the fruit-type set for each starting tree.
    - Extend until the number of types exceeds two, recording the best length.

    Related: Longest Substring With At Most K Distinct Characters.
    """

    # Function to find the maximum
    # fruits the basket can have
    def totalFruits(self, fruits):

        # Length of the input array
        n = len(fruits)

        # Variable to store the
        # maximum length of substring
        maxLen = 0

        # Iterate through all possible
        # starting points of the substring
        for i in range(n):

            # Use set to track
            # different types of fruits
            s = set()

            for j in range(i, n):

                # Add fruit type to the set
                s.add(fruits[j])

                # Check if the number of different
                # fruits is within the allowed limit
                if len(s) <= 2:

                    # Calculate the length
                    # of current substring
                    length = j - i + 1

                    maxLen = max(maxLen, length)
                else:
                    break

        # Return the maximum length
        return maxLen

# SC: O(3).

# =====================================================
# Better:
# Approach: Frequency map with a full shrink when a third type appears.
# Pattern: Removing the last copy of a type frees one of the two baskets.


class SolutionBetter:
    """
    Steps:
    - Add each fruit to the window and track its count.
    - Shrink until at most two types remain, then update the longest length.

    Related: Longest Substring With At Most K Distinct Characters.
    """

    # Function to find the maximum
    # fruits the basket can have
    def totalFruits(self, fruits):

        # Length of the input array
        n = len(fruits)

        # Variable to store the
        # maximum length of substring
        maxLen = 0

        # Dictionary to track the count of each
        # fruit type in the current window
        mpp = {}

        # Pointers for the sliding window approach
        l, r = 0, 0

        while r < n:
            mpp[fruits[r]] = mpp.get(fruits[r], 0) + 1

            # If number of different fruits exceeds
            # 2 shrink the window from the left
            if len(mpp) > 2:
                while len(mpp) > 2:
                    mpp[fruits[l]] -= 1
                    if mpp[fruits[l]] == 0:
                        del mpp[fruits[l]]
                    l += 1

            # If number of different fruits
            # is at most 2, update maxLen
            if len(mpp) <= 2:
                maxLen = max(maxLen, r - l + 1)

            r += 1

        # Return the maximum fruit
        return maxLen

# TC: O(2N).
# SC: O(3).

# =====================================================
# Optimal:
# Approach: Frequency map with one left move when over the type limit.
# Pattern: Move both ends together to try another window of the same width.


class Solution:
    """
    Steps:
    - Add the new fruit and move left once if more than two types are present.
    - Delete a type when its count hits zero and record lengths only when valid.

    Related: Longest Substring With At Most K Distinct Characters.
    """

    # Function to find the maximum
    # fruits the basket can have
    def totalFruits(self, fruits):

        # Length of the input array
        n = len(fruits)

        # Variable to store the
        # maximum length of substring
        maxLen = 0

        # Dictionary to track the count of each
        # fruit type in the current window
        mpp = {}

        # Pointers for the sliding window approach
        l, r = 0, 0

        while r < n:
            mpp[fruits[r]] = mpp.get(fruits[r], 0) + 1

            # If number of different fruits exceeds
            # 2 shrink the window from the left
            if len(mpp) > 2:
                mpp[fruits[l]] -= 1
                if mpp[fruits[l]] == 0:
                    del mpp[fruits[l]]
                l += 1

            # If number of different fruits
            # is at most 2, update maxLen
            if len(mpp) <= 2:
                maxLen = max(maxLen, r - l + 1)

            r += 1

        # Return the maximum fruit
        return maxLen

# TC: O(N).
# SC: O(d), where d is the number of distinct input values.
