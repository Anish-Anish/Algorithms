"""
Minimum time taken to burn the BT from a given Node

Given a target node data and a root of binary tree. If the target is set on
fire, determine the shortest amount of time needed to burn the entire binary
tree.

It is known that in 1 second all nodes connected to a given node get burned.
That is its left child, right child, and parent.

Example 1:
    Input: root = [1, 2, 3, 4, null, 5, 6, null, 7]. target = 1
    Diagram:
                  1
               ┌──┴─────┐
               2        3
         ┌─────┘     ┌──┴──┐
         4           5     6
         └──┐
            7
    Output: 3
    Explanation: The node with value 1 is set on fire.
        In 1st second it burns node 2 and node 3.
        In 2nd second it burns nodes 4, 5, 6.
        In 3rd second it burns node 7.

Example 2:
    Input: root = [1, 2, 3, null, 5, null, 4], target = 4
    Diagram:
               1
         ┌─────┴──┐
         2        3
         └──┐     └──┐
            5        4
    Output: 4
    Explanation: The node with value 4 is set on fire.
        In 1st second it burns node 3.
        In 2nd second it burns node 1.
        In 3rd second it burns node 2.
        In 4th second it burns node 5.

Constraints:
    1 <= Number of Nodes <= 10^4
    -10^5 <= Node.val <= 10^5
    All Node.val values are unique.
    target will always be present in tree

Worked example:
    1. Start the fire at child 2 of root 4, with sibling 6.
    2. After one unit 4 burns, and after two units 6 burns. The answer is 2.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Binary Trees / FAQs
"""

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class TreeNodeDFS1:

    def __init__(self, val):
        # Store the value of the node
        self.data = val

        # Store the left child
        self.left = None

        # Store the right child
        self.right = None

# =====================================================
# BFS:
# Approach: Breadth-first traversal.
# Pattern: Process equally distant states together before going farther.


class SolutionBFS:
    """
    Steps:
    - Start by using BFS to establish a map where each node is associated with
      its parent. This mapping helps in tracking the parent of each node,
      facilitating upward traversal during the fire spread simulation.
    - Locate the node where the fire begins. This node will serve as the
      starting point for the BFS that simulates the spread of the fire through
      the tree.
    - Initiate another BFS from the starting node to model how the fire spreads
      through the tree. During this traversal, consider all possible directions:
      left, right, and upward, ensuring that each node is only processed once.

    Related: Print all nodes at a distance of K in BT.
    """

    def timeToBurnTree(self, root, start):
        # Map to store parent nodes
        mpp = {}
        # Get the target node (starting node for burning)
        target = self.bfsToMapParents(root, mpp, start)
        # Find the maximum distance to burn the tree
        maxi = self.findMaxDistance(mpp, target)
        return maxi

    # Method to map parents of all nodes using BFS
    def bfsToMapParents(self, root, mpp, start):
        # Queue for BFS
        q = [root]
        res = None

        while q:
            # Get the front node from the queue
            node = q.pop(0)
            # Check if this is the start node
            if node.data == start:
                res = node
            # Map the left child to its parent
            if node.left:
                mpp[node.left] = node
                q.append(node.left)
            # Map the right child to its parent
            if node.right:
                mpp[node.right] = node
                q.append(node.right)
        return res

    # Method to find the maximum distance to burn the tree
    def findMaxDistance(self, mpp, target):
        # Queue for BFS to find max distance
        q = [target]
        # Set to check visited nodes
        vis = {target}
        maxi = 0

        while q:
            size = len(q)
            fl = 0

            for _ in range(size):
                node = q.pop(0)

                # Check left child
                if node.left and node.left not in vis:
                    fl = 1
                    vis.add(node.left)
                    q.append(node.left)

                # Check right child
                if node.right and node.right not in vis:
                    fl = 1
                    vis.add(node.right)
                    q.append(node.right)

                # Check parent node
                if node in mpp and mpp[node] not in vis:
                    fl = 1
                    vis.add(mpp[node])
                    q.append(mpp[node])

            # Increment max distance if any node was burned
            if fl == 1:
                maxi += 1
        return maxi

# TC: O(N).

# =====================================================
# DFS:
# Approach: Depth-first traversal.
# Pattern: Finish the reachable branch before returning to its parent.


class Solution:
    """
    Steps:
    - Perform a DFS traversal of the binary tree while calculating the height of
      every subtree.
    - For each node, maintain the distance from that node to the starting node.
      If the starting node is not present in a subtree, its distance remains
      unset.
    - When the starting node is found, set its distance to 0 and use the heights
      of its left and right subtrees to update the maximum burning time.

    Related: Print all nodes at a distance of K in BT.
    """

    def __init__(self):
        # Store the maximum time required to burn the tree
        self.ans = 0

    def dfs(self, node, start):

        # Return height 0 and distance -1 for an empty subtree
        if node is None:
            return 0, -1

        # Find the height and start-node distance in the left subtree
        left_height, left_dist = self.dfs(node.left, start)

        # Find the height and start-node distance in the right subtree
        right_height, right_dist = self.dfs(node.right, start)

        # Store the distance from the current node to the starting node
        dist = -1

        # Check whether the current node is the starting node
        if node.data == start:

            # Distance from the starting node to itself is 0
            dist = 0

            # Fire can spread down both subtrees
            self.ans = max(
                self.ans,
                left_height,
                right_height
            )

        # Check whether the starting node exists in the left subtree
        elif left_dist != -1:

            # Distance from the current node to the starting node
            dist = left_dist + 1

            # Fire can move through the current node into the right subtree
            self.ans = max(
                self.ans,
                dist + right_height
            )

        # Check whether the starting node exists in the right subtree
        elif right_dist != -1:

            # Distance from the current node to the starting node
            dist = right_dist + 1

            # Fire can move through the current node into the left subtree
            self.ans = max(
                self.ans,
                dist + left_height
            )

        # Calculate the height of the current subtree
        height = 1 + max(left_height, right_height)

        # Return the height and distance to the starting node
        return height, dist

    def timeToBurnTree(self, root, start):

        # Reset the answer before starting the DFS
        self.ans = 0

        # Perform DFS to calculate the required burning time
        self.dfs(root, start)

        # Return the maximum time required to burn the tree
        return self.ans

# TC: O(N).
# SC: O(H).
