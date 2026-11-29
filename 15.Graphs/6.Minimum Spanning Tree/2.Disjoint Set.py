"""
Disjoint Set

Design a disjoint set (also called union-find) data structure that supports the
following operations:

DisjointSet(int n) initializes the disjoint set with n elements.

void unionByRank(int u, int v) merges the sets containing u and v using the rank
heuristic.

void unionBySize(int u, int v) merges the sets containing u and v using the size
heuristic.

bool find(int u, int v) checks if the elements u and v are in the same set and
returns true if they are, otherwise false.

Example 1:
    Input:
        ["DisjointSet", "unionByRank", "unionBySize", "find", "find"]
        [[5], [0, 1], [2, 3], [0, 1], [0, 3]]
    Output:
        [null, null, null, true, false]
    Explanation:
        DisjointSet ds = new DisjointSet(5); // Initialize a disjoint set with 5
        elements
        ds.unionByRank(0, 1); // Merge sets containing 0 and 1 using rank
        ds.unionBySize(2, 3); // Merge sets containing 2 and 3 using size
        ds.find(0, 1); // Returns true as 0 and 1 are in the same set
        ds.find(0, 3); // Returns false as 0 and 3 are not in the same set

Example 2:
    Input:
        ["DisjointSet", "unionBySize", "unionBySize", "find", "find"]
        [[3], [0, 1], [1, 2], [0, 2], [0, 1]]
    Output:
        [null, null, null, true, true]
    Explanation:
        DisjointSet ds = new DisjointSet(3); // Initialize a disjoint set with 3
        elements
        ds.unionBySize(0, 1); // Merge sets containing 0 and 1 using size
        ds.unionBySize(1, 2); // Merge sets containing 1 and 2 using rank
        ds.find(0, 2); // Returns true as 0 and 2 are in the same set
        ds.find(0, 1); // Returns true as 0 and 1 are in the same set

Constraints:
    1 <= n <= 10^4
    0 <= u, v < n
    At most 5 * 10^4 calls will be made to unionByRank, unionBySize, and find

Worked example:
    1. Union 1 with 2, then 2 with 3.
    2. A find for 1 and a find for 3 now return the same representative.

Source:
https://takeuforward.org/practice/dsa/disjoint-set-
"""

# =====================================================
# Disjoint Set Union by Rank:
# Approach: Find component representatives and merge them with union operations.
# Pattern: Representative equality answers whether two elements are in the same


class DisjointSetDisjointSetUnionbyRank:
    """
    Steps:
    - Find component representatives and merge them with union operations.
    - Representative equality answers whether two elements are in the same set.

    Related: Find the MST weight.
    """

    # Constructor
    def __init__(self, n):
        # Resize the arrays
        self.rank = [0] * (n + 1)
        self.parent = [i for i in range(n + 1)]
        self.size = [1] * (n + 1)

    # Helper function to find ultimate
    # parent along with path compression
    def findUPar(self, node):
        # Base case
        if node == self.parent[node]:
            return node

        # Backtracking step for path compression
        self.parent[node] = self.findUPar(self.parent[node])
        return self.parent[node]

    # Function to determine if two nodes
    # are in the same component or not
    def find(self, u, v):
        # Return true if both have same ultimate parent
        return self.findUPar(u) == self.findUPar(v)

    # Function to perform union of
    # two nodes based on ranks
    def unionByRank(self, u, v):
        # Get the ultimate parents of both nodes
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)

        # Return if nodes already belong to the same component
        if ulp_u == ulp_v:
            return

        # Otherwise, join the node to the other
        # node having higher ranks among the two
        if self.rank[ulp_u] < self.rank[ulp_v]:
            # Update the parent
            self.parent[ulp_u] = ulp_v
        elif self.rank[ulp_v] < self.rank[ulp_u]:
            # Update the parent
            self.parent[ulp_v] = ulp_u
        else:
            # Update the parent
            self.parent[ulp_v] = ulp_u
            # Update the rank
            self.rank[ulp_u] += 1

    # Function to perform union of
    # two nodes based on sizes
    def unionBySize(self, u, v):
        # Get the ultimate parents of both nodes
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)

        # Return if nodes already belong to the same component
        if ulp_u == ulp_v:
            return

        # Otherwise, join the node belonging to the smaller
        # component to the node belonging to bigger component
        if self.size[ulp_u] < self.size[ulp_v]:
            # Update the parent
            self.parent[ulp_u] = ulp_v
            # Update the size
            self.size[ulp_v] += self.size[ulp_u]
        else:
            # Update the parent
            self.parent[ulp_v] = ulp_u
            # Update the size
            self.size[ulp_u] += self.size[ulp_v]

# TC: O(1).
# SC: O(2N).

# =====================================================
# Disjoint Set Union by Size:
# Approach: Find component representatives and merge them with union operations.
# Pattern: Representative equality answers whether two elements are in the same


class DisjointSet:
   """
   Steps:
   - Find component representatives and merge them with union operations.
   - Representative equality answers whether two elements are in the same set.

   Related: Find the MST weight.
   """

   # Constructor
   def __init__(self, n):
       # Resize the arrays
       self.rank = [0] * (n + 1)
       self.parent = [i for i in range(n + 1)]
       self.size = [1] * (n + 1)

   # Helper function to find ultimate
   # parent along with path compression
   def findUPar(self, node):
       # Base case
       if node == self.parent[node]:
           return node

       # Backtracking step for path compression
       self.parent[node] = self.findUPar(self.parent[node])
       return self.parent[node]

   # Function to determine if two nodes
   # are in the same component or not
   def find(self, u, v):
       # Return true if both have same ultimate parent
       return self.findUPar(u) == self.findUPar(v)

   # Function to perform union of
   # two nodes based on ranks
   def unionByRank(self, u, v):
       # Get the ultimate parents of both nodes
       ulp_u = self.findUPar(u)
       ulp_v = self.findUPar(v)

       # Return if nodes already belong to the same component
       if ulp_u == ulp_v:
           return

       # Otherwise, join the node to the other
       # node having higher ranks among the two
       if self.rank[ulp_u] < self.rank[ulp_v]:
           # Update the parent
           self.parent[ulp_u] = ulp_v
       elif self.rank[ulp_v] < self.rank[ulp_u]:
           # Update the parent
           self.parent[ulp_v] = ulp_u
       else:
           # Update the parent
           self.parent[ulp_v] = ulp_u
           # Update the rank
           self.rank[ulp_u] += 1

   # Function to perform union of
   # two nodes based on sizes
   def unionBySize(self, u, v):
       # Get the ultimate parents of both nodes
       ulp_u = self.findUPar(u)
       ulp_v = self.findUPar(v)

       # Return if nodes already belong to the same component
       if ulp_u == ulp_v:
           return

       # Otherwise, join the node belonging to the smaller
       # component to the node belonging to bigger component
       if self.size[ulp_u] < self.size[ulp_v]:
           # Update the parent
           self.parent[ulp_u] = ulp_v
           # Update the size
           self.size[ulp_v] += self.size[ulp_u]
       else:
           # Update the parent
           self.parent[ulp_v] = ulp_u
           # Update the size
           self.size[ulp_u] += self.size[ulp_v]

# TC: O(1).
# SC: O(2N).
