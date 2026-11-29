"""
LFU Cache

Design and implement a data structure for a Least Frequently Used (LFU) cache.

Implement the LFUCache class with the following functions:

LFUCache(int capacity): Initialize the object with the specified capacity.

int get(int key): Retrieve the value of the key if it exists in the cache;
otherwise, return -1.

void put(int key, int value): Update the value of the key if it is present in
the cache, or insert the key if it is not already present. If the cache has
reached its capacity, invalidate and remove the least frequently used key before
inserting a new item. In case of a tie (i.e., two or more keys with the same
frequency), invalidate the least recently used key.

A use counter is maintained for each key in the cache to determine the least
frequently used key. The key with the smallest use counter is considered the
least frequently used.

When a key is first inserted into the cache, its use counter is set to 1 due to
the put operation. The use counter for a key in the cache is incremented
whenever a get or put operation is called on it.

Ensure that the functions get and put run in O(1) average time complexity.

Example 1:
    Input:
        ["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get",
        "get", "get"]
        [[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]
    Output:
        [null, null, null, 1, null, -1, 3, null, -1, 3, 4]
    Explanation:
        // cnt(x) = the use counter for key x
        // cache=[] will show the last used order for tiebreakers (leftmost
        element is most recent)
        LFUCache lfu = new LFUCache(2);
        lfu.put(1, 1); // cache=[1,_], cnt(1)=1
        lfu.put(2, 2); // cache=[2,1], cnt(2)=1, cnt(1)=1
        lfu.get(1); // return 1
        // cache=[1,2], cnt(2)=1, cnt(1)=2
        lfu.put(3, 3); // 2 is the LFU key because cnt(2)=1 is the smallest,
        invalidate 2.
        // cache=[3,1], cnt(3)=1, cnt(1)=2
        lfu.get(2); // return -1 (not found)
        lfu.get(3); // return 3
        // cache=[3,1], cnt(3)=2, cnt(1)=2
        lfu.put(4, 4); // Both 1 and 3 have the same cnt, but 1 is LRU,
        invalidate 1.
        // cache=[4,3], cnt(4)=1, cnt(3)=2
        lfu.get(1); // return -1 (not found)
        lfu.get(3); // return 3
        // cache=[3,4], cnt(4)=1, cnt(3)=3
        lfu.get(4); // return 4
        // cache=[4,3], cnt(4)=2, cnt(3)=3

Example 2:
    Input:
        ["LFUCache", "put", "put", "put", "put", "put", "get", "get", "get",
        "get", "get"]
        [[3], [5, 7], [4, 6], [3, 5], [2, 4], [1, 3], [1], [2], [3], [4], [5]]
    Output:
        [null, null, null, null, null, null, 3, 4, 5, -1, -1]
    Explanation:
        // cnt(x) = the use counter for key x
        // cache=[] will show the last used order for tiebreakers (leftmost
        element is most recent)
        LFUCache lfu = new LFUCache(3);
        lfu.put(5, 7); // cache=[5], cnt(5)=1
        lfu.put(4, 6); // cache=[4,5], cnt(4)=1, cnt(5)=1
        lfu.put(3, 5); // cache=[3,4,5], cnt(3)=1, cnt(4)=1, cnt(5)=1
        lfu.put(2, 4); // 5 is the LFU key because cnt(5)=1 is the smallest,
        invalidate 5.
        // cache=[2,3,4], cnt(2)=1, cnt(3)=1, cnt(4)=1
        lfu.put(1, 3); // 4 is the LFU key because cnt(4)=1 is the smallest,
        invalidate 4.
        // cache=[1,2,3], cnt(1)=1, cnt(2)=1, cnt(3)=1
        lfu.get(1); // return 3
        // cache=[1,2,3], cnt(1)=2, cnt(2)=1, cnt(3)=1
        lfu.get(2); // return 4
        // cache=[2,1,3], cnt(1)=2, cnt(2)=2, cnt(3)=1
        lfu.get(3); // return 5
        // cache=[3,2,1], cnt(1)=2, cnt(2)=2, cnt(3)=2
        lfu.get(4); // return -1 (not found)
        lfu.get(5); // return -1 (not found)

Constraints:
    1 <= capacity <= 10^3
    0 <= key <= 10^4
    0 <= value <= 10^5
    At most 10^5 calls will be made to get and put.

Worked example:
    1. With capacity 2, insert (1, 10) and (2, 20), then get(1). Key 1 now has
       frequency 2.
    2. Insert (3, 30), evicting frequency-1 key 2. Get(3) raises key 3 to
       frequency 2.
    3. Insert (4, 40). Keys 1 and 3 tie, so the older key 1 is evicted.

Source:
https://takeuforward.org/practice/dsa/lfu-cache
"""

class Node:
   def __init__(self, _key, _value):
       self.key = _key
       self.value = _value
       self.cnt = 1
       self.next = None
       self.prev = None

class List:
   def __init__(self):
       self.size = 0  # Size
       self.head = Node(0, 0)  # Dummy head
       self.tail = Node(0, 0)  # Dummy tail
       self.head.next = self.tail
       self.tail.prev = self.head

   # Function to add node in front
   def addFront(self, node):
       temp = self.head.next
       node.next = temp
       node.prev = self.head
       self.head.next = node
       temp.prev = node
       self.size += 1

   # Function to remove node from the list
   def removeNode(self, delnode):
       prevNode = delnode.prev
       nextNode = delnode.next
       prevNode.next = nextNode
       nextNode.prev = prevNode
       self.size -= 1

# =====================================================
# Solution:
# Approach: Use a dictionary plus one recency list per frequency.
# Pattern: Frequency picks the eviction bucket, and age breaks ties within it.


class LFUCache:
    """
    Steps:
    - Promote a key to the front of the next frequency bucket on access.
    - On overflow, evict the oldest key in the minimum-frequency bucket.

    Related: LRU Cache.
    """

    def __init__(self, capacity):
        # Set the capacity
        self.maxSizeCache = capacity
        self.minFreq = 0  # Set minimum frequency
        self.curSize = 0  # Set current frequency

        # Hashmap to store the key-nodes pairs
        self.keyNode = {}

        # Hashmap to maintain the lists
        # having different frequencies
        self.freqListMap = {}

    # Method to update frequency of data-items
    def updateFreqListMap(self, node):
        # Remove from Hashmap
        del self.keyNode[node.key]

        # Update the frequency list hashmap
        self.freqListMap[node.cnt].removeNode(node)

        # If node was the last node having its frequency
        if (node.cnt == self.minFreq and
            self.freqListMap[node.cnt].size == 0):

            # Update the minimum frequency
            self.minFreq += 1

        # Creating a dummy list for next higher frequency
        nextHigherFreqList = List()

        # If the next higher frequency list already exists
        if node.cnt + 1 in self.freqListMap:

            # Update pointer to already existing list
            nextHigherFreqList = self.freqListMap[node.cnt + 1]

        # Increment the count of data-item
        node.cnt += 1

        # Add the node in front of higher frequency list
        nextHigherFreqList.addFront(node)

        # Update the frequency list map
        self.freqListMap[node.cnt] = nextHigherFreqList
        self.keyNode[node.key] = node

    # Method to get the value of key from LFU cache
    def get(self, key):
        # Return the value if key exists
        if key in self.keyNode:
            node = self.keyNode[key]  # Get the node
            val = node.value  # Get the value
            self.updateFreqListMap(node)  # Update the frequency
            # Return the value
            return val

        # Return -1 if key is not found
        return -1

    def put(self, key, value):

        # If the size of Cache is 0,
        # no data-items can be inserted
        if self.maxSizeCache == 0:
            return

        # If key already exists
        if key in self.keyNode:
            node = self.keyNode[key]  # Get the node
            node.value = value  # Update the value
            self.updateFreqListMap(node)  # Update the frequency
        else:
            # If cache limit is reached
            if self.curSize == self.maxSizeCache:
                # Remove the least frequently used data-item
                list = self.freqListMap[self.minFreq]
                del self.keyNode[list.tail.prev.key]
                # Update the frequency map
                self.freqListMap[self.minFreq].removeNode(list.tail.prev)
                self.curSize -= 1  # Decrement the current size of cache

            self.curSize += 1  # Increment the current cache size
            # Adding new value to the cache,
            # set its frequency to 1
            self.minFreq = 1

            # Create a dummy list
            listFreq = List()

            # If the list already exists
            if self.minFreq in self.freqListMap:

                # Update the pointer to already present list
                listFreq = self.freqListMap[self.minFreq]

            # Create the node to store data-item
            node = Node(key, value)

            # Add the node to dummy list
            listFreq.addFront(node)

            # Add the node to Hashmap
            self.keyNode[key] = node

            # Update the frequency list map
            self.freqListMap[self.minFreq] = listFreq

# TC: O(N).
# SC: O(capacity + f), with f the number of frequency buckets kept.
