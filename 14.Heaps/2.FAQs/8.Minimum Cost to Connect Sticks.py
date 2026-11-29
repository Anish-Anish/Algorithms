"""
Minimum Cost to Connect Sticks

You have some sticks with positive integer lengths. You can connect any two
sticks together to form a longer stick by paying a cost equal to the sum of
their lengths. You must connect all the sticks into one single stick.

Return the minimum cost of connecting all the sticks.

Example 1:
    Input: sticks = [2, 4, 3]
    Output: 14
    Explanation:
        Connect sticks 2 and 3 → cost = 2 + 3 = 5 (sticks = [5, 4]),
        Connect sticks 4 and 5 → cost = 4 + 5 = 9 (sticks = [9]),
        Total cost = 5 + 9 = 14

Example 2:
    Input: sticks = [1, 8, 3, 5]
    Output: 30
    Explanation:
        Connect 1 and 3 → cost = 1 + 3 = 4 (sticks = [4, 8, 5]),
        Connect 4 and 5 → cost = 4 + 5 = 9 (sticks = [9, 8]),
        Connect 8 and 9 → cost = 8 + 9 = 17 (sticks = [17]),
        Total cost = 4 + 9 + 17 = 30

Constraints:
    1 <= sticks.length <= 10^4
    1 <= stcks[i] <= 10^4

Worked example:
    1. For [2, 3, 4], merge 2 and 3 for cost 5.
    2. Join the new stick of length 5 with 4 for cost 9. The total is 14.

Source:
https://takeuforward.org/practice/dsa/minimum-cost-to-connect-sticks
"""

import heapq

# =====================================================
# Brute Force:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForce:
    """
    Steps:
    - The goal is to merge all sticks into one while minimizing the total cost.
    - Each merge operation adds two sticks together, with the cost being the sum
      of their lengths.
    - The process continues until only one stick remains in the list.

    Related: Design Twitter.
    """

    # This function computes the minimum
    # cost to connect all sticks into one.
    # The approach follows a brute-force recursive method.
    # Parameters:
    # - sticks: A list containing the lengths of sticks.
    # Returns:
    # - The minimum cost required to connect all sticks into one.
    def connectSticks(self, sticks):
        # Base Case: If there is only one stick left,
        # no more merging is required. The cost in this case is zero.
        if len(sticks) == 1:
            return 0

        # Initialize the minimum cost result with the
        # maximum possible integer value. This ensures that
        # we correctly track the minimum merging
        # cost across all possibilities.
        minCostResult = float('inf')

        # Iterate through all possible pairs of
        # sticks and merge them. This follows a brute-force
        # approach where every pair is considered,
        # and the cost is computed recursively.
        for i in range(len(sticks)):
            for j in range(i + 1, len(sticks)):
                # Create a new list to store the remaining sticks
                # after merging the current pair.
                # The merged stick's length is the sum of the selected sticks.
                newSticks = []
                mergedCost = sticks[i] + sticks[j]

                # Add all sticks except the ones at indices i and j.
                # This ensures that the merged stick is
                # included in place of the removed ones.
                for k in range(len(sticks)):
                    if k != i and k != j:
                        newSticks.append(sticks[k])
                newSticks.append(mergedCost)

                # Compute the total cost recursively.
                # The cost of merging sticks[i] and sticks[j] is
                # added to the result of the recursive call.
                cost = mergedCost + self.connectSticks(newSticks)

                # Update the minimum cost found so far by comparing
                # with the current computed cost.
                minCostResult = min(minCostResult, cost)

        # Return the minimum cost obtained after
        # evaluating all possible merging scenarios.
        return minCostResult

# TC: O(N!).
# SC: O(N).

# =====================================================
# Optimal:
# Approach: Repeatedly merge the two smallest sticks with a min-heap.
# Pattern: A merged stick can be charged again, so combine shorter ones first.


class Solution:
    """
    Steps:
    - To solve the problem efficiently, a greedy approach using a min-heap
      (priority queue) is applied.
    - The goal is to always merge the two smallest sticks first, as this
      minimizes the total cost.
    - The following steps explain how the solution is constructed.

    Related: Design Twitter.
    """

    # This function computes the minimum cost
    # to connect all sticks into one.
    # The approach follows a greedy method using
    # a min-heap (priority queue).
    # Parameters:
    # - sticks: A list containing the lengths of sticks.
    # Returns:
    # - The minimum cost required to connect all sticks into one.
    def connectSticks(self, sticks):
        # Initialize a variable to store the
        # total cost of merging sticks.
        # This variable accumulates the cost
        # of each merge operation.
        totalCost = 0

        # Declare a min-heap (priority queue) to always
        # fetch the smallest sticks efficiently.
        # The heapq module in Python implements a min-heap.
        heapq.heapify(sticks)

        # Continue merging sticks until only one remains.
        # The two smallest sticks are selected, merged,
        # and pushed back into the heap.
        # The merging cost is added to the total cost.
        while len(sticks) > 1:
            # Extract the two smallest sticks from the heap.
            # These sticks have the least cost of merging.
            stick1 = heapq.heappop(sticks)
            stick2 = heapq.heappop(sticks)

            # Compute the cost of merging the two sticks.
            # Add this cost to the total accumulated cost.
            cost = stick1 + stick2
            totalCost += cost

            # Insert the merged stick back into the heap.
            # This ensures that the next smallest elements
            # are always accessible.
            heapq.heappush(sticks, cost)

        # Return the minimum total cost
        # obtained after all sticks are merged.
        return totalCost%(2**32)

# TC: O(N log N).
# SC: O(N).
