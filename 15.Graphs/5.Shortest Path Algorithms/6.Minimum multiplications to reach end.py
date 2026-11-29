"""
Minimum multiplications to reach end

Given start, end, and an array arr of n numbers. At each step, the start is
multiplied by any number in the array and then a mod operation with 100000 is
done to get the new start.

Find the minimum steps in which the end can be achieved starting from the start.
If it is not possible to reach the end, then return -1.

Example 1:
    Input: arr = [2, 5, 7], start = 3, end = 30
    Output: 2
    Explanation:
        Step 1: 3*2 = 6 % 100000 = 6
        Step 2: 6*5 = 30 % 100000 = 30
        Therefore, in minimum 2 multiplications, we reach the end number which
        is treated as a destination node of a graph here.

Example 2:
    Input: arr = [3, 4, 65], start = 7, end = 66175
    Output: 4
    Explanation:
        Step 1: 7*3 = 21 % 100000 = 21
        Step 2: 21*3 = 63 % 100000 = 63
        Step 3: 63*65 = 4095 % 100000 = 4095
        Step 4: 4095*65 = 266175 % 100000 = 66175
        Therefore, in minimum 4 multiplications we reach the end number which is
        treated as a destination node of a graph here.

Constraints:
    1 <= n <= 10^4
    1 <= arr[i] <= 10^4
    1 <= start, end < 10^5

Worked example:
    1. With multipliers 2 and 3, start at 2 and target 12.
    2. Reach 4 by multiplying by 2, then 12 by multiplying by 3. It takes two
       steps.

Source:
https://takeuforward.org/practice/dsa/minimum-multiplications-to-reach-end
"""

from collections import deque

# =====================================================
# Solution:
# Approach: Use BFS on residues reached by a multiplication.
# Pattern: The modulo operation bounds how many distinct states can be visited.


class Solution:
    """
    Steps:
    - Create a array to store minimum steps to reach a node initialized to
      infinity for all possible values. Set the distance of the starting value
      (start) to 0. Use a queue to perform BFS.
    - Perform BFS traversal starting from the source node (start value).
    - For each node(value), update the distance of its adjacent nodes(values) if
      a shorter path is found and push the node in the queue. Return the steps
      taken if end value is reached.

    Related: Cheapest flight within K stops.
    """

    # Function to determine minimum
    # multiplications to reach end
    def minimumMultiplications(self, arr, start, end):

        # Base case
        if start == end:
            return 0

        # Size of array
        n = len(arr)
        mod = 100000 # mod

        # Array to store minimum
        # steps (distance array)
        minSteps = [float('inf')] * 100000

        # Queue to implement
        # Dijkstra's algorithm
        q = deque()

        # Mark initial position as 0
        minSteps[start] = 0

        # Add the initial node to queue
        q.append((0, start))

        # Until the queue is empty
        while q:

            # Get the element
            steps, val = q.popleft()

            # Check for adjacent neighbors
            for i in range(n):

                # Value of neighboring node
                num = (val * arr[i]) % mod

                # If end is reached, return steps taken
                if num == end:
                    return steps + 1

                # Check if the current steps taken is
                # less than earlier known steps
                if steps + 1 < minSteps[num]:

                    # Update the known steps
                    minSteps[num] = steps + 1

                    # Insert the pair in queue
                    q.append((steps + 1, num))

        # Return -1 if reaching
        # end is not possible
        return -1

# TC: O(100000*N).
# SC: O(100000*N).
