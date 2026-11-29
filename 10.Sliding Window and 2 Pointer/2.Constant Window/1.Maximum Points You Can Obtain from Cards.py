"""
Maximum Points You Can Obtain from Cards

Given N cards arranged in a row, each card has an associated score denoted by
the cardScore array.

Choose exactly k cards. In each step, a card can be chosen either from the
beginning or the end of the row.

The score is the sum of the scores of the chosen cards.

Return the maximum score that can be obtained.

Example 1:
    Input: cardScore = [1, 2, 3, 4, 5, 6] , k = 3
    Output: 15
    Explanation: Choosing the rightmost cards will maximize your total score. So
        optimal cards chosen are the rightmost three cards 4 , 5 , 6.
        The score is 4 + 5 + 6 => 15.

Example 2:
    Input: cardScore = [5, 4, 1, 8, 7, 1, 3 ] , k = 3
    Output: 12
    Explanation: In first step we will choose card from beginning with score of
        5.
        In second step we will choose the card from beginning again with score
        of 4.
        In third step we will choose the card from end with score of 3.
        The total score is 5 + 4 + 3 => 12

Constraints:
    1 <= cardScore.length <= 10^5
    1 <= cardScore[i] <= 10^4
    1 <= k <= cardScore.length

Worked example:
    1. Take k = 3 from [5, 2, 9, 1, 7]. The first three cards sum to 16.
    2. Replace one left pick at a time with a right pick. The new totals are 14,
       13, and 17.
    3. The splits were all left through all right. The maximum is 17.

Source:
https://takeuforward.org/practice/dsa/maximum-points-you-can-obtain-from-cards-
"""

# =====================================================
# Solution:
# Approach: Slide the split between the left and right picks.
# Pattern: Taking exactly k cards leaves only k + 1 end-pick splits to try.


class Solution:
    """
    Steps:
    - Start with the sum of the first k cards.
    - Replace one left pick with one right pick at a time and track the best
      sum.

    Related: Max Consecutive Ones III.
    """

    # Function to calculate the maximum
    # score after picking k cards
    def maxScore(self, cardScore, k):
        lSum = 0
        rSum = 0
        maxSum = 0

        # Calculate the initial sum of the first k cards
        for i in range(k):
            lSum += cardScore[i]

            # Initialize maxSum with the
            # sum of the first k cards
            maxSum = lSum

        # Initialize rightIndex to iterate array from last
        rightIndex = len(cardScore) - 1

        for i in range(k - 1, -1, -1):

            # Remove the score of the ith card from left sum
            lSum -= cardScore[i]

            # Add the score of the card
            # from the right to the right sum
            rSum += cardScore[rightIndex]

            # Move to the next card from the right
            rightIndex -= 1

            # Update maxSum with the maximum sum found so far
            maxSum = max(maxSum, lSum + rSum)

        # Return the maximum score found
        return maxSum

# TC: O(2*k).
