"""
Hand of Straights

You are given an array of integers hand, where hand[i] is the value on the i-th
card that Alice owns.

Alice wants to split her entire hand into groups such that:

every group contains exactly groupSize cards, and

the card values in each group form a sequence of groupSize consecutive integers
(e.g. [3, 4, 5], [10, 11, 12, 13]).

Return true if such a rearrangement is possible; otherwise return false.

Example 1:
    Input: hand = [1,2,3,6,2,3,4,7,8], groupSize = 3
    Output: true
    Explanation:
        One possible partition is [1,2,3] [2,3,4] [6,7,8].

Example 2:
    Input: hand = [1,2,3,4,5], groupSize = 4
    Output: false
    Explanation:
        There is no way to split the hand into groups of 4 consecutive cards.

Constraints:
    1 <= hand.length <= 10^4
    0 <= hand[i] <= 10^9
    1 <= groupSize <= hand.length

Worked example:
    1. For [1, 2, 2, 3, 3, 4] and group size 3, consume [1, 2, 3].
    2. The remainder is [2, 3, 4], so both groups are valid.

Source:
https://takeuforward.org/practice/dsa/hand-of-straights
"""

# =====================================================
# Brute:
# Approach: Sort and scan candidates.
# Pattern: Sorting can group values or establish priority.


class SolutionBrute:
    """
    Steps:
    - Use a boolean array or multiset to mark used cards.
    - Iterate through each card, if it’s not used, start a group from it.
    - Try to find the next groupSize - 1 consecutive cards and mark them used.

    Related: Task Scheduler.
    """

    # Checks whether the hand can be divided
    # into groups of consecutive cards.
    def isNStraightHand(self, hand, groupSize):
        # Group formation is impossible
        # if the total size is not divisible.
        if len(hand) % groupSize != 0:
            return False

        # Sort the cards to process them in order.
        hand.sort()

        # Tracks which cards are already used.
        used = [False] * len(hand)

        # Try to form a group from each unused card.
        for i in range(len(hand)):
            if used[i]:
                continue

            used[i] = True
            count = 1
            next_value = hand[i] + 1

            # Search for the required consecutive cards.
            for j in range(i + 1, len(hand)):
                if count == groupSize:
                    break

                if not used[j] and hand[j] == next_value:
                    used[j] = True
                    next_value += 1
                    count += 1

            # Return false if a complete group cannot be formed.
            if count != groupSize:
                return False

        return True

# TC: O(n²).
# SC: O(n).

# =====================================================
# Optimal:
# Approach: Start each straight at the smallest remaining card.
# Pattern: A smallest unused card must start a group of consecutive cards.


class Solution:
    """
    Steps:
    - Check if hand.size() is divisible by groupSize.
    - Count frequencies of all card values using a map.
    - Sort the unique keys of the map.

    Related: Task Scheduler.
    """

    def isNStraightHand(self, hand, groupSize):
        # If total cards not divisible, can't form groups
        if len(hand) % groupSize != 0:
            return False

        # Count frequency of each card
        from collections import Counter
        freq = Counter(hand)

        # Sort card values
        for card in sorted(freq):
            count = freq[card]
            if count > 0:
                # Try forming a sequence
                for i in range(1, groupSize):
                    if freq[card + i] < count:
                        return False
                    freq[card + i] -= count
        return True

# TC: O(n log n).
# SC: O(n).
