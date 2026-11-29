"""
Implement Min Heap

You need to implement the Min Heap with the following given methods.

insert (x) -> insert value x to the min heap

getMin -> Output the minimum value from min heap

exctractMin -> Remove the minimum element from the heap

heapSize -> return the current size of the heap

isEmpty -> returns if heap is empty or not

changeKey (ind, val) -> update the value at given index to val (index will be
given 0-based indexing)

initializeHeap -> Initialize the heap

Example 1:
    Input: operation = [ "initializeheap", "insert", "insert", "insert",
        "getMin", "heapSize", "isEmpty", "extractMin", "changeKey" , "getMin" ]
        nums = [ [4], [1], [10], [0, 16] ]
    Output: [ null, null, null, null, 1, 3, 0, null, null, 10 ]
    Explanation: In 1st operation we initialize the heap to empty heap.
        In 2nd, 3rd, 4th operation we insert 4, 1, 10 to the heap respectively.
        The heap after 4th operation will be -> [1, 4, 10].
        In 5th operation we output the minimum element from the heap i.e. 1.
        In 6th operation we output the size of the current heap i.e. 3.
        In 7th operation we output whether the heap is empty or not i.e. false
        (0).
        In 8th operation we remove the minimum element from heap. So the ne heap
        becomes -> [4, 10].
        In 9th operation we change the 0th index element to 16. So new heap
        becomes -> [16, 10]. After heapify -> [10, 16].
        In 10th operation we output the minimum element of the heap i.e. 10.

Constraints:
    1 <= n <= 10^5
    -10^5 <= nums[i] <= 10^5

Worked example:
    1. Insert 4, 1, then 3. The minimum is 1.
    2. Extract 1 and restore heap order. The next minimum is 3.

Source:
https://takeuforward.org/practice/dsa/implement-min-heap
"""

# =====================================================
# Solution:
# Approach: Track the minimum at the root of an array-backed heap.
# Pattern: Insertion sifts up, and root removal restores order by sifting down.


class Solution:
    """
    Steps:
    - Track the minimum at the root of an array-backed heap.
    - Insertion sifts up, and root removal restores order by sifting down.

    Related: Build heap from a given Array.
    """

    def __init__(self):
        self.arr = []  # list to store the min-heap
        self.count = 0  # to store the count of elements in min-heap

    # Function to recursively heapify the array upwards
    def heapifyUp(self, arr, ind):
        parentInd = (ind - 1)//2

        # If current index holds smaller value than the parent
        if ind > 0 and arr[ind] < arr[parentInd]:
            # Swap the values at the two indices
            arr[ind], arr[parentInd] = arr[parentInd], arr[ind]

            # Recursively heapify the upper nodes
            self.heapifyUp(arr, parentInd)

        return

    # Function to recursively heapify the array downwards
    def heapifyDown(self, arr, ind):
        n = len(arr)  # Size of the array

        # To store the index of smallest element
        smallestInd = ind

        # Indices of the left and right children
        leftChildInd = 2*ind + 1
        rightChildInd = 2*ind + 2

        # If the left child holds smaller value, update the smallest index
        if leftChildInd < n and arr[leftChildInd] < arr[smallestInd]:
            smallestInd = leftChildInd

        # If the right child holds smaller value, update the smallest index
        if rightChildInd < n and arr[rightChildInd] < arr[smallestInd]:
            smallestInd = rightChildInd

        # If the smallest element index is updated
        if smallestInd != ind:
            # Swap the largest element with the current index
            arr[smallestInd], arr[ind] = arr[ind], arr[smallestInd]

            # Recursively heapify the lower subtree
            self.heapifyDown(arr, smallestInd)

        return

    # Method to intialize the min-heap data structure
    def initializeHeap(self):
        self.arr.clear()
        self.count = 0

    # Method to insert a given value in the min-heap
    def insert(self, key):
        # Insert the value at the back of the list
        self.arr.append(key)

        # Heapify upwards
        self.heapifyUp(self.arr, self.count)
        self.count += 1  # Increment the counter

        return

    # Method to change the value at a given index in min-heap
    def changeKey(self, index, new_val):
        # If the current value is replaced with a smaller value
        if self.arr[index] > new_val:
            self.arr[index] = new_val
            self.heapifyUp(self.arr, index)
        # Else if the current value is replaced with a larger value
        else:
            self.arr[index] = new_val
            self.heapifyDown(self.arr, index)

        return

    # Method to extract the minimum value from the min-heap
    def extractMin(self):
        ele = self.arr[0]  # minimum value in the heap

        # Swap the top value with the value at last index
        self.arr[0], self.arr[self.count - 1] = (
            self.arr[self.count - 1], self.arr[0]
        )

        # Pop the minimum value from the list
        self.arr.pop()
        self.count -= 1  # Decrement the counter

        # Heapify the root value downwards
        if self.count > 0:
            self.heapifyDown(self.arr, 0)

    # Method to return if the min-heap is empty
    def isEmpty(self):
        return (self.count == 0)

    # Method to return the minimum value in the min-heap
    def getMin(self):
        # Returning the value stored at the root
        return self.arr[0]

    # Method to return the size of min-heap
    def heapSize(self):
        return self.count

# SC: O(N).
