"""
LRU Cache

Design a data structure that follows the constraints of Least Recently Used
(LRU) cache.

Implement the LRUCache class:

LRUCache(int capacity): We need to initialize the LRU cache with positive size
capacity.

int get(int key): Returns the value of the key if the key exists, otherwise
return -1.

void put(int key,int value): Update the value of the key if the key exists.
Otherwise, add the key-value pair to the cache. If the number of keys exceeds
the capacity from this operation, evict the least recently used key.

The functions get and put must each run in O(1) average time complexity.

Note : In Input is provided in 2D array format where the first number in each
array denotes the operation (1-put, 2-get) to perform. The next integers are the
values used for the operation.

Example 1:
    Input: Capacity = 2, nums = [ [1, 1, 1], [1, 2, 2], [2, 1], [1, 3, 3], [2,
        2], [1, 4, 4], [2, 1], [2, 3], [2, 4] ]
    Output:
        [null, null, 1, null, -1, null, -1, 3, 4]
    Explanation:
        LRUCache lRUCache = new LRUCache(2);
        1^st entry of nums is (1, 1, 1). 1 - represents put call.
        lRUCache.put(1, 1); // cache is {1=1}
        2^nd entry of nums is (1, 2, 2). 1 - represents put call.
        lRUCache.put(2, 2); // cache is {1=1, 2=2}
        3^rd entry of nums is (2, 1). 2 - represents get call. lRUCache.get(1);
        // return 1
        lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
        lRUCache.get(2); // returns -1 (not found)
        lRUCache.put(4, 4); // LRU key was 1, evicts key 1, cache is {4=4, 3=3}
        lRUCache.get(1); // return -1 (not found)
        lRUCache.get(3); // return 3
        lRUCache.get(4); // return 4

Example 2:
    Input: Capacity = 1, nums = [[1, 1, 1], [1, 2, 2], [2, 1], [1, 3, 3], [2,
        2], [1, 4, 4], [2, 3]]
    Output:
        [null, null, -1, null, -1, null, -1]
    Explanation:
        LRUCache lRUCache = new LRUCache(1);
        lRUCache.put(1, 1); // cache is {1=1}
        lRUCache.put(2, 2); // evicts key 1, cache is {2=2}
        lRUCache.get(1); // returns -1 (not found)
        lRUCache.put(3, 3); // evicts key 2, cache is {3=3}
        lRUCache.get(2); // returns -1 (not found)
        lRUCache.put(4, 4); // evicts key 3, cache is {4=4}
        lRUCache.get(3); // returns -1 (not found)

Constraints:
    1 <= capacity <= 1000
    0 <= key <= 10^4
    0 <= value <= 10^5
    At most 10^5 calls will be made to get and put.

Worked example:
    1. With capacity 2, insert (1, 10) and (2, 20), then get(1) to make key 1
       most recent.
    2. Insert (3, 30). Key 2 is least recent and gets evicted.
    3. Now get(2) returns -1, and get(1) returns 10.

Source:
https://takeuforward.org/practice/dsa/lru-cache
"""

class Node:
    def __init__(self, key=-1, val=-1):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

# =====================================================
# Solution:
# Approach: Use a dictionary and a doubly linked recency list.
# Pattern: A key map and a recency list give direct lookup and eviction.


class LRUCache:
    """
    Steps:
    - Move every accessed or updated node to the most-recent end.
    - When full, evict the least-recent node before inserting a new one.

    Related: LFU Cache.
    """

    def __init__(self, capacity):
        self.mpp = {} # Map data structure
        self.cap = capacity # Capacity
        self.head = Node() # Dummy head pointer
        self.tail = Node() # Dummy tail pointer

        # Make the connections
        self.head.next = self.tail
        self.tail.prev = self.head

    # Private method to delete node from doubly linked list
    def deleteNode(self, node):
        # Get the previous and next pointers
        prevNode = node.prev
        nextNode = node.next

        # Remove pointers to node
        prevNode.next = nextNode
        nextNode.prev = prevNode

    # Private method to insert node after head
    def insertAfterHead(self, node):
        nextNode = self.head.next
        self.head.next = node
        nextNode.prev = node
        node.prev = self.head
        node.next = nextNode

    # Method to get the key from cache
    def get(self, key_):
        # Return -1 if it is not present in cache
        if key_ not in self.mpp:
            return -1

        node = self.mpp[key_] # Get the node
        val = node.val # Get the value

        # Delete the node
        self.deleteNode(node)
        # Insert this node to front as it was recently used
        self.insertAfterHead(node)

        # Return the stored value
        return val

    # Method to update value if key exists, otherwise insert the key-value pair
    def put(self, key_, value):
        # Update the value if key is already present
        if key_ in self.mpp:
            node = self.mpp[key_] # Get the node
            node.val = value # Update the value

            # Delete the node
            self.deleteNode(node)
            # Insert this node to front as it was recently used
            self.insertAfterHead(node)

            return

        # Check if the capacity limit has reached
        if len(self.mpp) == self.cap:
            # Get the least recently used node
            node = self.tail.prev

            # Delete node from map
            del self.mpp[node.key]

            # Delete node from doubly linked list
            self.deleteNode(node)

        # Create a new node
        newNode = Node(key_, value)

        # Insert it in map
        self.mpp[key_] = newNode

        # Insert in doubly linked list
        self.insertAfterHead(newNode)

# TC: O(N).
# SC: O(cap).
