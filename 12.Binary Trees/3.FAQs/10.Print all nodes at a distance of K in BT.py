"""
Print all nodes at a distance of K in BT

Given the root of a binary tree, the value of a target node target, and an
integer k. Return an array of the values of all nodes that have a distance k
from the target node.

The answer can be returned in any order (N represents null).

Note: Although input shows target as a value, internally it refers to the
TreeNode with that value.

Example 1:
    Input: root = [3, 5, 1, 6, 2, 0, 8, N, N, 7, 4] , target = 5, k = 2
    Diagram:
                        3
            ┌───────────┴─────┐
            5                 1
         ┌──┴─────┐        ┌──┴──┐
         6        2        0     8
               ┌──┴──┐
               7     4
    Output: [1, 4, 7]
    Explanation: The nodes that are a distance 2 from the target node (with
        value 5) have values 7, 4, and 1.

Example 2:
    Input: root = [3, 5, 1, 6, 2, 0, 8, N, N, 7, 4] , target = 5, k = 3
    Diagram:
                        3
            ┌───────────┴─────┐
            5                 1
         ┌──┴─────┐        ┌──┴──┐
         6        2        0     8
               ┌──┴──┐
               7     4
    Output: [0, 8]
    Explanation: The nodes that are a distance 3 from the target node (with
        value 5) have values 0, 8.

Constraints:
    1 <= Number of Nodes <= 10^3
    -10^4 <= Node.val <= 10^4
    All the values Node.val are unique.
    target is the value of one of the nodes in the tree
    0 <= k <= 10^3

Worked example:
    1. Use root 4 with children 2 and 6, and start at node 2.
    2. At distance 1 reach 4, and at distance 2 reach 6.

Source:
https://takeuforward.org/practice/dsa/print-all-nodes-at-a-distance-of-k-in-bt
"""

from collections import deque, defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

# =====================================================
# Solution:
# Approach: Index parents and run distance-limited BFS.
# Pattern: Parent pointers let the search move in all tree directions.


class Solution:
    """
    Steps:
    - Traverse the tree to create a mapping from each node to its parent.
    - Use a queue to perform a breadth-first search starting from the target
      node.
    - Explore neighbors of the current node in three directions: left child,
      right child, and parent.

    Related: Maximum Width of BT.
    """

    def distanceK(self, root, target, k):
        # Step 1: Create a map to store the parent of each node
        parent_map = {}
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node.left:
                parent_map[node.left] = node
                queue.append(node.left)
            if node.right:
                parent_map[node.right] = node
                queue.append(node.right)

        # Step 2: Use BFS to find all nodes at distance k from the target
        result = []
        visited = set()
        queue = deque([target])
        visited.add(target)
        current_distance = 0

        # Continue BFS until the desired distance is reached
        while queue:
            if current_distance == k:
                # Collect all nodes at distance k
                result.extend(node.data for node in queue)
                return result
            for _ in range(len(queue)):
                node = queue.popleft()
                # Check left child
                if node.left and node.left not in visited:
                    visited.add(node.left)
                    queue.append(node.left)
                # Check right child
                if node.right and node.right not in visited:
                    visited.add(node.right)
                    queue.append(node.right)
                # Check parent
                if node in parent_map and parent_map[node] not in visited:
                    visited.add(parent_map[node])
                    queue.append(parent_map[node])
            current_distance += 1

        return result
