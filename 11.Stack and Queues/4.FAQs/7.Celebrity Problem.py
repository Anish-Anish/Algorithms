"""
Celebrity Problem

A celebrity is a person who is known by everyone else at the party but does not
know anyone in return. Given a square matrix M of size N x N where M[i][j] is 1
if person i knows person j, and 0 otherwise, determine if there is a celebrity
at the party. Return the index of the celebrity or -1 if no such person exists.

Note that M[i][i] is always 0.

Example 1:
    Input: M = [ [0, 1, 1, 0], [0, 0, 0, 0], [1, 1, 0, 0], [0, 1, 1, 0] ]
    Output: 1
    Explanation: Person 1 does not know anyone and is known by persons 0, 2, and
        3. Therefore, person 1 is the celebrity.

Example 2:
    Input: M = [ [0, 1], [1, 0] ]
    Output: -1
    Explanation: Both persons know each other, so there is no celebrity.

Constraints:
    1 <= N <= 3000
    0 <= M[][] <= 1

Worked example:
    1. For M = [[0, 1, 0], [0, 0, 0], [0, 1, 0]], persons 0 and 2 know person 1.
    2. Person 1's row is all zeros, and the other rows have a 1 in column 1.
    3. Return 1 as the celebrity.

Source:
https://takeuforward.org/practice/dsa/celebrity-problem
"""

# =====================================================
# Brute:
# Approach: Count incoming and outgoing acquaintance edges.
# Pattern: A celebrity has n - 1 incoming edges and zero outgoing edges.


class SolutionBrute:
    """
    Steps:
    - Scan the matrix to count who knows each person and whom they know.
    - Return the person with the required counts, or -1.

    Related: Next Greater Element.
    """

    # Function to find the index of celebrity
    def celebrity(self, M):

        # Size of given matrix
        n = len(M)

        # To store count of people who
        # know person of index i
        knowMe = [0] * n

        # To store count of people who
        # the person of index i knows
        Iknow = [0] * n

        # Traverse on given matrix
        for i in range(n):
            for j in range(n):

                # If person i knows person j
                if M[i][j] == 1:
                    knowMe[j] += 1
                    Iknow[i] += 1

        # Traverse for all persons to find the celebrity
        for i in range(n):

            # Return the index of celebrity
            if knowMe[i] == n - 1 and Iknow[i] == 0:
                return i

        # Return -1 if no celebrity is found
        return -1

# TC: O(N^2).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Eliminate candidates in pairs and verify the survivor.
# Pattern: Knowing someone rules you out. If you know them, they stay.


class Solution:
    """
    Steps:
    - Compare candidates from both ends and eliminate anyone who fails the rule.
    - Check the remaining person's entire row and column.

    Related: Next Greater Element.
    """

    # Function to find the index of celebrity
    def celebrity(self, M):

        # Size of given matrix
        n = len(M)

        # Top and Down pointers
        top, down = 0, n - 1

        # Traverse for all the people
        while top < down:

            # If top knows down,
            # it can not be a celebrity
            if M[top][down] == 1:
                top += 1

            # If down knows top,
            # it can not be a celebrity
            elif M[down][top] == 1:
                down -= 1

            # If both do not know each other,
            # both cannot be the celebrity
            else:
                top += 1
                down -= 1

        # Return -1 if no celebrity is found
        if top > down:
            return -1

        # Check if the person pointed
        # by top is celebrity
        for i in range(n):
            if i == top:
                continue

            # Check if it is not a celebrity
            if M[top][i] == 1 or M[i][top] == 0:
                return -1

        # Return the index of celebrity
        return top

# TC: O(N).
# SC: O(1).
