"""
Candy

A line of N kids is standing there. The rating values listed in the integer
array ratings are assigned to each kid.

These kids are receiving candy, according to the following criteria:

There must be at least one candy for every child.

Kids whose scores are higher than their neighbours receive more candies than
their neighbours.

Return the minimum number of candies needed to distribute among children.

Example 1:
    Input: ratings = [1, 0, 5]
    Output: 5
    Explanation: The distribution of candies will be 2 , 1 , 2 to first , second
        , third child respectively.

Example 2:
    Input: ratings = [1, 2, 2]
    Output: 4
    Explanation: The distribution of candies will be 1 , 2 , 1 to first , second
        , third child respectively.
        The third gets only 1 candy because it satisfy above two criteria.

Constraints:
    1 <= n <= 5 * 10^4
    0 <= ratings[i] <= 10^5

Worked example:
    1. For ratings = [1, 3, 4, 2, 1, 0], the ascent to rating 4 needs a peak of
       at least 3 candies.
    2. The three descending steps need 4 at the peak so they can receive 3, 2,
       and 1.
    3. The minimum allocation is [1, 2, 4, 3, 2, 1], totaling 13.

Source:
https://takeuforward.org/practice/dsa/candy
"""

# =====================================================
# Brute Force:
# Approach: Two passes with a separate array for each direction.
# Pattern: Taking the larger directional requirement satisfies both neighbors.


class SolutionBruteForce:
    """
    Steps:
    - Compute the minimum candies required from the left and from the right.
    - Sum the larger requirement for each child.

    Related: Shortest Job First.
    """

    # To calculate number of candies
    def candy(self, ratings):
        # Get number of children
        n = len(ratings)
        # If no children, return 0
        if n == 0:
            return 0

        # Initialize lists to store candies
        # for each child from left and right
        left = [1] * n
        right = [1] * n

        # Left to right pass
        # Traverse the ratings from left to right
        # to adjust candies based on ratings
        for i in range(1, n):
            # If the current child's rating is
            # higher than the previous one
            if ratings[i] > ratings[i - 1]:
                # Give the current child one
                # more candy than the previous one
                left[i] = left[i - 1] + 1

        # Right to left pass
        # Traverse the ratings from right to left
        # to adjust candies based on ratings
        for i in range(n - 2, -1, -1):
            # If the current child's rating is
            # higher than the next one
            if ratings[i] > ratings[i + 1]:
                # Give the current child one
                # more candy than the next one
                right[i] = right[i + 1] + 1

        # Combine results
        # Calculate the total number of candies
        # needed by taking the maximum from
        # left and right for each child
        ans = 0
        for i in range(n):
            # Each child gets the maximum
            # candies from left and right
            ans += max(left[i], right[i])

        # Return total
        return ans

# TC: O(3N).
# SC: O(2N).

# =====================================================
# Better:
# Approach: Store the left requirements and track the right count on the fly.
# Pattern: A right-to-left pass only needs the next child's right requirement.


class SolutionBetter:
    """
    Steps:
    - Save the left requirements in an array.
    - Scan backward with a running right requirement and add the larger count at
      each position.

    Related: Shortest Job First.
    """

    # To calculate number of candies
    def candy(self, ratings):
        # Get number of children
        n = len(ratings)
        # If no children, return 0
        if n == 0:
            return 0

        # Initialize vectors to store candies
        # for each child from left and right
        left = [1] * n

        # Left to right pass
        for i in range(1, n):
            # If the current child's rating
            # is higher than the previous one
            if ratings[i] > ratings[i - 1]:
                # Give the current child one
                # more candy than the previous one
                left[i] = left[i - 1] + 1

        cur = 1
        right = 1
        sum_candies = max(1, left[n - 1])

        # Right to left pass
        for i in range(n - 2, -1, -1):
            # If the current child's rating
            # is higher than the next one
            if ratings[i] > ratings[i + 1]:
                # Give the current child one
                # more candy than the next one
                cur = right + 1
            else:
                cur = 1
            right = cur
            sum_candies += max(left[i], cur)

        # Return total
        return sum_candies

# TC: O(2N).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Count candies along rising and falling runs in one pass.
# Pattern: A peak must cover the larger candy requirement of its two slopes.


class Solution:
    """
    Steps:
    - Count one candy at a flat step and accumulate the rising and falling runs.
    - Raise the peak if the descent requires more candies than the ascent.

    Related: Shortest Job First.
    """

    # To calculate the number of candies
    def candy(self, ratings):
        # Size of the ratings array
        n = len(ratings)

        # Initialize index variable
        i = 1

        # Initialize the total number of candies,
        # starting with one candy for the first child
        sum = 1

        # Loop the ratings array
        while i < n:

            # Check if the current child's rating
            # is equal to the previous one
            if ratings[i] == ratings[i - 1]:

                # If so, give the current child one
                # more candy than the previous one
                sum += 1

                # Move to the next child
                i += 1

                # Skip the rest of the loop and
                # move to the next iteration
                continue

            # Initialize the candy count
            # for increasing rating trend
            peak = 1

            # Loop through increasing ratings trend
            while i < n and ratings[i] > ratings[i - 1]:

                # Increment candy count
                # for increasing trend
                peak += 1

                # Update the total
                # number of candies
                sum += peak

                # Move to next
                i += 1

            # Initialize the candy count
            # for decreasing rating trend
            down = 1

            # Loop through decreasing ratings trend
            while i < n and ratings[i] < ratings[i - 1]:

                # Update the total number of
                # candies for decreasing trend
                sum += down

                # Move to next
                i += 1

                # Increment the candy
                # count for decreasing trend
                down += 1

            # Check if the candy count for
            # decreasing trend exceeds the peak
            if down > peak:
                # Adjust the total number of
                # candies to satisfy the condition
                sum += (down - peak)

        # Return total candies
        return sum

# TC: O(N).
# SC: O(1).
