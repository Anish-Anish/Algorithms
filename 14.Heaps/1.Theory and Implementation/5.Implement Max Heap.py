"""
Implement Max Heap

You need to implement the Max Heap with the following given methods.

insert (x) -> insert value x to the max heap

getMax -> Output the maximum value from the max heap

exctractMax -> Remove the maximum element from the heap

heapSize -> return the current size of the heap

isEmpty -> returns if heap is empty or not

changeKey (ind, val) -> update the value at given index to val (index will be
given 0-based indexing)

initializeHeap -> Initialize the heap

Note: When extracting max, if both left and right children are equal, you must
swap with the LEFT child.

Example 1:
    Input: operation = [ "initializeHeap", "insert", "insert", "insert",
        "getMax", "heapSize", "isEmpty", "exctractMax", "changeKey" , "getMax" ]
        nums = [ [4], [1], [10], [0, 16] ]
    Output: [ null, null, null, null, 10, 3, 0, null, null, 16 ]
    Explanation:
        In 1st operation we initialize the heap to empty heap.
        In 2nd, 3rd, 4th operation we insert 4, 1, 10 to the heap respectively.
        The heap after 4th operation will be -> [10, 4, 1].
        In 5th operation we output the maximum element from the heap i.e. 10.
        In 6th operation we output the size of the current heap i.e. 3.
        In 7th operation we output whether the heap is empty or not i.e. false
        (0).
        In 8th operation we remove the maximum element from heap. So the ne heap
        becomes -> [4, 1].
        In 9th operation we change the 0th index element to 16. So new heap
        becomes -> [16, 1]. After heapify -> [16, 1].
        In 10th operation we output the maximum element of the heap i.e. 16.

Example 2:
    Input: operation = [ "initializeHeap", "insert", "insert", "exctractMax",
        "getMax", "insert", "heapSize", "isEmpty", "exctractMax", "changeKey" ,
        "getMax" ]
        nums = [ [4], [1], [4], [0, 2] ]
    Output: [ null, null, null, null, 1, null, 2, 0, null, null, 2 ]
    Explanation:
        In 1st operation we initialize the heap to empty heap.
        In 2nd, 3rd operation we insert 4, 1 to the heap respectively. The heap
        after 4th operation will be -> [4, 1].
        In 4th operation we remove the maximum element from heap. So the ne heap
        becomes -> [1].
        In 5th operation we output the maximum element of the heap i.e. 1.
        In 6th operation we operation we insert 4 to the heap. The heap after
        6th operation will be -> [4, 1].
        In 7th operation we output the size of the current heap i.e. 2.
        In 8th operation we output whether the heap is empty or not i.e. false
        (0).
        In 9th operation we remove the maximum element from heap. So the ne heap
        becomes -> [1].
        In 10th operation we change the 0th index element to 2. So new heap
        becomes -> [2].
        In 11th operation we output the maximum element of the heap i.e. 2.

Constraints:
    1 <= n <= 10^5
    -10^5 <= nums[i] <= 10^5

Worked example:
    1. Insert 4, 1, then 7. The maximum is 7.
    2. Extract 7. After restoring order the maximum is 4.

Source:
https://takeuforward.org/practice/dsa/implement-max-heap
"""

# =====================================================
# Solution:
# Approach: Maintain a max-heap in an array.
# Pattern: The maximum stays at the root as keys move up or down after updates.


class Solution:
    """
    Steps:
    - Maintain a max-heap in an array.
    - The maximum stays at the root as keys move up or down after updates.

    Related: Implement Min Heap.
    """

    def __init__(self):
        self.arr = []  # list to store the max-heap
        self.count = 0  # to store the count of elements in max-heap

    # Function to recursively heapify the array upwards
    def heapifyUp(self, ind):
        parentInd = (ind - 1)//2

        # If current index holds larger value than the parent
        if ind > 0 and self.arr[ind] > self.arr[parentInd]:
            # Swap the values at the two indices
            self.arr[ind], self.arr[parentInd] = (
                self.arr[parentInd], self.arr[ind]
            )

            # Recursively heapify the upper nodes
            self.heapifyUp(parentInd)
        return

    # Function to recursively heapify the array downwards
    def heapifyDown(self, ind):
        n = len(self.arr)  # Size of the array

        # To store the index of largest element
        largestInd = ind

        # Indices of the left and right children
        leftChildInd = 2*ind + 1
        rightChildInd = 2*ind + 2

        # If the left child holds larger value, update the largest index
        if leftChildInd < n and self.arr[leftChildInd] > self.arr[largestInd]:
            largestInd = leftChildInd

        # If the right child holds larger value, update the largest index
        if rightChildInd < n and self.arr[rightChildInd] > self.arr[largestInd]:
            largestInd = rightChildInd

        # If the largest element index is updated
        if largestInd != ind:
            # Swap the largest element with the current index
            self.arr[largestInd], self.arr[ind] = (
                self.arr[ind], self.arr[largestInd]
            )

            # Recursively heapify the lower subtree
            self.heapifyDown(largestInd)
        return

    # Method to intialize the max-heap data structure
    def initializeHeap(self):
        self.arr.clear()
        self.count = 0

    # Method to insert a given value in the max-heap
    def insert(self, key):
        # Insert the value at the back of the list
        self.arr.append(key)

        # Heapify upwards
        self.heapifyUp(self.count)
        self.count += 1  # Increment the counter
        return

    # Method to change the value at a given index in max-heap
    def changeKey(self, index, new_val):
        # If the current value is replaced with a larger value
        if self.arr[index] < new_val:
            self.arr[index] = new_val
            self.heapifyUp(index)
        # Otherwise (if the current value is replaced with smaller value)
        else:
            self.arr[index] = new_val
            self.heapifyDown(index)
        return

    # Method to extract the maximum value from the max-heap
    def extractMax(self):
        ele = self.arr[0]  # maximum value in the heap

        # Swap the top value with the value at last index
        self.arr[0], self.arr[self.count - 1] = (
            self.arr[self.count - 1], self.arr[0]
        )

        # Pop the maximum value from the list
        self.arr.pop()
        self.count -= 1  # Decrement the counter

        # Heapify the root value downwards
        if self.count > 0:
            self.heapifyDown(0)

    # Method to return if the max-heap is empty
    def isEmpty(self):
        return (self.count == 0)

    # Method to return the maximum value in the max-heap
    def getMax(self):
        # Return the value stored at the root
        return self.arr[0]

    # Method to return the size of max-heap
    def heapSize(self):
        return self.count

# SC: O(N).
