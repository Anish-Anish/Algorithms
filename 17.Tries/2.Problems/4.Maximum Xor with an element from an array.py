"""
Maximum Xor with an element from an array

Given an array nums consisting of non-negative integers and a queries array,
where queries[i] = [x_i, m_i].

The answer to the i-th query is the maximum bitwise XOR value of x_i and any
element of nums that does not exceed m_i. In other words, the answer is
max(nums[j] XOR x_i) for all j such that nums[j] <= m_i. If all elements in nums
are larger than m_i, then the answer is -1.

Return an integer array answer where answer.length == queries.length and
answer[i] is the answer to the i-th query.

Example 1:
    Input: nums = [4, 9, 2, 5, 0, 1] , queries = [ [3, 0], [3, 10], [7, 5],
        [7,9] ]
    Output: [3, 10, 7, 14]
    Explanation:
        1^st query : x = 3, m = 0. There are only one numbers less than equal to
        m i.e 0. 0 XOR 3 = 3. The answer is 3.
        2^nd query : x = 3, m = 10. The maximum XOR is 3 XOR 9 = 10.
        3^rd query : x = 7, m = 5. The maximum XOR is 7 XOR 0 = 7.
        4^th query : x = 7, m = 9. The maximum XOR is 7 XOR 9 = 14.

Example 2:
    Input: nums = [0, 1, 2, 3, 4] , queries = [ [3, 1], [1, 3], [5, 6] ]
    Output: [3, 3, 7]
    Explanation:
        1^st query : x = 3, m = 1. There are only two numbers less than equal to
        m i.e 0 , 1. 0 XOR 3 = 3, 1 XOR 3 = 2. The larger value is 3.
        2^nd query : x = 1, m = 3. The maximum XOR is 1 XOR 2 = 3
        3^rd query : x = 5, m = 6. The maximum XOR is 5 XOR 2 = 7.

Constraints:
    1 <= nums.length , queries.length <= 10^5
    queries[i].length == 2
    0 <= nums[i] , x_i , m_i <= 10^9

Worked example:
    1. For [1, 2, 7] and query x = 3 with limit 2, insert only 1 and 2.
    2. 3 XOR 1 is 2, larger than 3 XOR 2. With limit 7, adding 7 raises the best
       to 4.

Source:
https://takeuforward.org/practice/dsa/maximum-xor-with-an-element-from-an-array
"""

class Node:
    def __init__(self):
        # Initialize child links (0 and 1)
        self.links = [None, None]

    # Check if a child node exists at a given index (0 or 1)
    def contains_key(self, ind):
        return self.links[ind] is not None

    # Get the child node at a given index (0 or 1)
    def get(self, ind):
        return self.links[ind]

    # Set the child node at a given index (0 or 1)
    def put(self, ind, node):
        self.links[ind] = node

class Trie:
    def __init__(self):
        # Initialize root node
        self.root = Node()

    # Function to insert a number into the trie
    def insert(self, num):
        # Start traversal
        node = self.root

        # Traverse each bit of the number
        for i in range(31, -1, -1):
            bit = (num >> i) & 1

            # If the current node doesn't have a child node at the current bit,
            # create one
            if not node.contains_key(bit):
                node.put(bit, Node())

            # Move to the child node corresponding to the current bit
            node = node.get(bit)

    # Function to find the maximum XOR value achievable with a given number
    def find_max(self, num):
        node = self.root
        max_num = 0

        # Traverse each bit of the number
        for i in range(31, -1, -1):
            bit = (num >> i) & 1

            # If there exists a different bit in the trie at the current
            # position, choose it to maximize XOR
            if node.contains_key(1 - bit):
                max_num = max_num | (1 << i)
                node = node.get(1 - bit)
            else:
                node = node.get(bit)

        # Return the maximum XOR value
        return max_num

# =====================================================
# Solution:
# Approach: Sort queries by limit and add eligible numbers to a bit trie.
# Pattern: Processing limits in order keeps the eligible set growing.


class Solution:
    """
    Steps:
    - Build a Trie Node to hold binary bits (0 and 1), and add methods to insert
      numbers and find the maximum XOR value.
    - Set up a list to store query results, and sort the numbers and queries by
      their limits. This way, we only insert necessary numbers into the Trie.
    - Go through the sorted numbers and queries. For each query, add numbers to
      the Trie up to the query's limit and use the Trie to find the highest XOR
      value for the query.

    Related: Maximum XOR of two numbers in an array.
    """

    # Function to handle the maximize XOR queries
    def maximizeXor(self, nums, queries):
        # Initialize list to store results of queries
        ans = [0] * len(queries)

        # List to store offline queries
        offline_queries = []

        # Sort the array of numbers
        nums.sort()

        # Convert queries to offline queries and store them in a list
        for index, query in enumerate(queries):
            offline_queries.append((query[1], query[0], index))

        # Sort queries based on their end points
        offline_queries.sort()

        i = 0
        trie = Trie()

        # Process each query
        for m, x, query_index in offline_queries:
            # Insert numbers into the trie until the current query's end point
            while i < len(nums) and nums[i] <= m:
                trie.insert(nums[i])
                i += 1

            # If there are numbers inserted into the trie, find the maximum XOR
            # value for the query range
            if i != 0:
                ans[query_index] = trie.find_max(x)
            else:
                ans[query_index] = -1

        # Return results
        return ans

# TC: O(32N + Q(logQ) + 32Q).
# SC: O(32N + Q).
