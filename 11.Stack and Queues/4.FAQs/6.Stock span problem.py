"""
Stock span problem

Given an array arr of size n, where each element arr[i] represents the stock
price on day i. Calculate the span of stock prices for each day.

The span S_i for a specific day i is defined as the maximum number of
consecutive previous days (including the current day) for which the stock price
was less than or equal to the price on day i.

Example 1:
    Input: n = 7, arr = [120, 100, 60, 80, 90, 110, 115]
    Output: [1, 1, 1, 2, 3, 5, 6]
    Explanation:
        Traversing the given input span:
        120 is greater than or equal to 120 and there are no more elements
        behind it so the span is 1,
        100 is greater than or equal to 100 and smaller than 120 so the span is
        1,
        60 is greater than or equal to 60 and smaller than 100 so the span is 1,
        80 is greater than or equal to 60, 80 and smaller than 100 so the span
        is 2,
        90 is greater than or equal to 60, 80, 90 and smaller than 100 so the
        span is 3,
        110 is greater than or equal to 60, 80, 90, 100, 110 and smaller than
        120 so the span is 5,
        115 is greater than or equal to all previous elements and smaller than
        120 so the span is 6.
        Hence the output will be 1 1 1 2 3 5 6.

Example 2:
    Input: n = 6, arr = [15, 13, 12, 14, 16, 20]
    Output: [1, 1, 1, 3, 5, 6]
    Explanation:
        Traversing the given input span:
        15 is greater than or equal to 15 and there are no more elements behind
        it, so the span is 1.
        13 is smaller than 15, so the span is 1.
        12 is smaller than 13, so the span is 1.
        14 is greater than or equal to 12 and 13, but smaller than 15, so the
        span is 3 (days with values 12, 13, and 14).
        16 is greater than or equal to 14, 12, 13, and 15, so the span is 5.
        20 is greater than or equal to all previous elements, so the span is 6.
        Hence the output will be 1 1 1 3 5 6.

Constraints:
    1 <= n <= 10^5
    1 <= arr[i] <= 10^9

Worked example:
    1. For prices [5, 3, 4, 4, 6], the first two days each have span 1.
    2. The two price-4 days reach back until price 5, giving spans 2 and 3.
    3. Price 6 spans all five days. Return [1, 1, 2, 3, 5].

Source:
https://takeuforward.org/practice/dsa/stock-span-problem
"""

# =====================================================
# Brute:
# Approach: Scan backward from each day while prices are at most today's.
# Pattern: The first earlier higher price ends the consecutive stretch.


class SolutionBrute:
    """
    Steps:
    - Start each count at the current day.
    - Move backward while the earlier price is at most today's price.

    Related: Next Greater Element.
    """

    # Function to find the span of stock
    # prices for each day
    def stockSpan(self, arr, n):

        # To store the answer
        ans = [0] * n

        # Traverse on the array
        for i in range(n):

            # To store the current span of stocks
            currSpan = 0

            # Traversing backwards to find stock span
            for j in range(i, -1, -1):

                # Update stock span
                if arr[j] <= arr[i]:
                    currSpan += 1

                # Else break out from loop
                else:
                    break

            # Store the current span
            ans[i] = currSpan

        # Return the result
        return ans

# TC: O(N^2).
# SC: O(1).

# =====================================================
# Optimal:
# Approach: Find previous greater indices with a monotonic stack.
# Pattern: The distance from the previous higher price is the stock span.


class Solution:
    """
    Steps:
    - Pop previous prices at or below the current one.
    - Subtract the nearest remaining index, or -1 if none exists, from today's
      index.

    Related: Next Greater Element.
    """

    # Function to find the indices of previous
    # greater element for each element in the array
    def findPGE(self, arr):

        n = len(arr) # size of array

        # To store the previous greater elements
        ans = [0] * n

        # Stack to get elements in LIFO fashion
        st = []

        # Start traversing from the front
        for i in range(n):

            # Get the current element
            currEle = arr[i]

            # Pop the elements in the stack until
            # the stack is not empty and the top
            # element is not the greater element
            while st and arr[st[-1]] <= currEle:
                st.pop()

            # If the greater element is not
            # found, stack will be empty
            if not st:
                ans[i] = -1

            # Else store the answer
            else:
                ans[i] = st[-1]

            # Push the current index in the stack
            st.append(i)

        # Return the result
        return ans

    # Function to find the span of stock prices for each day
    def stockSpan(self, arr, n):

        # Get the indices of previous greater elements
        PGE = self.findPGE(arr)

        # To store the answer
        ans = [0] * n

        # Compute the result
        for i in range(n):
            ans[i] = i - PGE[i]

        # Return the result
        return ans

# TC: O(N).
# SC: O(N).
