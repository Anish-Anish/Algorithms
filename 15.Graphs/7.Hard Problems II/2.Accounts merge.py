"""
Accounts merge

Given a list of accounts where each element account [i] is a list of strings,
where the first element account [i][0] is a name, and the rest of the elements
are emails representing emails of the account.

Now, merge these accounts. Two accounts definitely belong to the same person if
there is some common email to both accounts. Note that even if two accounts have
the same name, they may belong to different people as people could have the same
name. A person can have any number of accounts initially, but all of their
accounts definitely have the same name.

After merging the accounts, return the accounts in the following format: the
first element of each account is the name, and the rest of the elements are
emails in sorted order.

Example 1:
    Input: N = 4,
        accounts =
        [["John","johnsmith@mail.com","john_newyork@mail.com"],
        ["John","johnsmith@mail.com","john00@mail.com"],
        ["Mary","mary@mail.com"],
        ["John","johnnybravo@mail.com"]]
    Output: [["John","john00@mail.com","john_newyork@mail.com",
        "johnsmith@mail.com"],
        ["Mary","mary@mail.com"],
        ["John","johnnybravo@mail.com"]]
    Explanation: The first and the second John are the same person as they have
        a common email. But the third Mary and fourth John are not the same as
        they do not have any common email. The result can be in any order but
        the emails must be in sorted order. The following is also a valid
        result:
        [['Mary', 'mary@mail.com'],
        ['John', 'johnnybravo@mail.com'],
        ['John', 'john00@mail.com' , 'john_newyork@mail.com',
        'johnsmith@mail.com' ]]

Example 2:
    Input: N = 6,
        accounts =
        [["John","j1@com","j2@com","j3@com"],
        ["John","j4@com"],
        ["Raj",”r1@com”, “r2@com”],
        ["John","j1@com","j5@com"],
        ["Raj",”r2@com”, “r3@com”],
        ["Mary","m1@com"]]
    Output: [["John","j1@com","j2@com","j3@com","j5@com"],
        ["John","j4@com"],
        ["Raj",”r1@com”, “r2@com”, “r3@com”],
        ["Mary","m1@com"]]
    Explanation: The first and the fourth John are the same person here as they
        have a common email. And the third and the fifth Raj are also the same
        person. So, the same accounts are merged.

Constraints:
    · 1 <= N <= 1000
    · 2 <= accounts[i].size <= 15
    · 1 <= accounts[i][j].size <= 30
    · accounts[i][0] consists of English letters.

Worked example:
    1. Ada's first account has a and b, and the second has b and c.
    2. The shared b merges them into one account containing a, b, and c.

Source:
https://takeuforward.org/practice/dsa/accounts-merge
"""

class DisjointSet:
    # To store the ranks, parents and
    # sizes of different set of vertices
    def __init__(self, n):
        self.rank = [0] * (n + 1)
        self.parent = list(range(n + 1))
        self.size = [1] * (n + 1)

    # Function to find ultimate parent
    def findUPar(self, node):
        if node == self.parent[node]:
            return node
        self.parent[node] = self.findUPar(self.parent[node])
        return self.parent[node]

    # Function to implement union by rank
    def unionByRank(self, u, v):
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)
        if ulp_u == ulp_v: return
        if self.rank[ulp_u] < self.rank[ulp_v]:
            self.parent[ulp_u] = ulp_v
        elif self.rank[ulp_v] < self.rank[ulp_u]:
            self.parent[ulp_v] = ulp_u
        else:
            self.parent[ulp_v] = ulp_u
            self.rank[ulp_u] += 1

    # Function to implement union by size
    def unionBySize(self, u, v):
        ulp_u = self.findUPar(u)
        ulp_v = self.findUPar(v)
        if ulp_u == ulp_v: return
        if self.size[ulp_u] < self.size[ulp_v]:
            self.parent[ulp_u] = ulp_v
            self.size[ulp_v] += self.size[ulp_u]
        else:
            self.parent[ulp_v] = ulp_u
            self.size[ulp_u] += self.size[ulp_v]

# =====================================================
# Solution:
# Approach: Union accounts that share an email address.
# Pattern: A shared email joins records transitively, even through another.


class Solution:
    """
    Steps:
    - Initialize a DSU structure to keep track of connected components (emails
      belonging to the same person).
    - Create a list to collect emails for each connected component.
    - Traverse the email-to-node mapping to collect all emails under their
      ultimate parent node.

    Related: Number of operations to make network connected.
    """

    # Function to merge the accounts
    def accountsMerge(self, accounts):
        n = len(accounts) # Number of accounts

        # Disjoint Set data structure
        ds = DisjointSet(n)

        # Hashmap to store the pair: {mails, node}
        mapMailNode = {}

        # Iterate on all the accounts
        for i in range(n):

            # Iterate on all the mails of the person
            for j in range(1, len(accounts[i])):

                # Get the mail
                mail = accounts[i][j]

                # If this mail was not already existing
                if mail not in mapMailNode:

                    # Add it to the hashmap
                    mapMailNode[mail] = i

                # Otherwise join it with the previous component
                else:
                    # Unite the components
                    ds.unionBySize(i, mapMailNode[mail])

        # To store the merged mails
        mergedMail = [[] for _ in range(n)]

        # Iterate on the Hashmap
        for mail, node in mapMailNode.items():
            root = ds.findUPar(node)
            mergedMail[root].append(mail)

        # To return the result
        ans = []

        # Iterate on all list of merged mails
        for i in range(n):

            # If a person has no mails, skip the iteration
            if not mergedMail[i]:
                continue

            # Otherwise, add all the merged mails of person
            mergedMail[i].sort()
            temp = [accounts[i][0]] + mergedMail[i]
            ans.append(temp)

        ans.sort()
        return ans

# TC: O(N+E).
# SC: O(N+E).
