Remove duplicates from sorted array

Given an integer array nums sorted in non-decreasing order, 
remove all duplicates in-place so that each unique element appears only once.
Return the number of unique elements in the array.


If the number of unique elements be k, then,
Change the array nums such that the first k elements of nums contain the unique values 
in the order that they were present originally.
The remaining elements, as well as the size of the array does not matter in terms of correctness.
The driver code will assess correctness by printing and checking only the first k elements of the modified array.


An array sorted in non-decreasing order is an array where every element to the right of an 
element is either equal to or greater in value than that element.


Example 1

    Input: nums = [0, 0, 3, 3, 5, 6]
    Output: 4

    Explanation:
    Resulting array = [0, 3, 5, 6, _, _]
    There are 4 distinct elements in nums and the elements marked as _ can have any value.


Example 2

    Input: nums = [-2, 2, 4, 4, 4, 4, 5, 5]
    Output: 4

    Explanation:
    Resulting array = [-2, 2, 4, 5, _, _, _, _]
    There are 4 distinct elements in nums and the elements marked as _ can have any value.

Example 3

    Input: nums = [-30, -30, 0, 0, 10, 20, 30, 30] Select the possible resulting array.

    Output: [-30, 0, 10, 20, 30, _, _, _]


Constraints

    1 <= nums.length <= 105
    -104 <= nums[i] <= 104
    nums is sorted in non-decreasing order.


===========================================

brute:

class Solution {
   public:
    int removeDuplicates(vector<int>& nums) {
        set<int> temp;

        for (int i = 0; i < nums.size(); i++) {
            temp.insert(nums[i]);
        }

        int j = 0;

        for (int val : temp) {
            nums[j++] = val;
        }

        return j;
    }
};

steps:
1. use set to store unique elements
2. copy set elements to nums

TC:
    - O(n log n) + n = O(n log n)

    O(n log n) for inserting n elements in set
    O(n) for copying set elements to nums
SC:
    - O(n) for set storage


===========================================

optimal:

Approach: selection sort style 2 pointers


class Solution {
   public:
    int removeDuplicates(vector<int>& nums) {
        int n = nums.size();

        int j = 0;
        for (int i = 1; i < n; i++) {
            if (nums[i] != nums[j]) {
                j++;
                nums[j] = nums[i];
            }
        }

        return j + 1;
    }
};



steps:
thought 💭: IDK HERE ALSO WE ARE TAKING 1st element as duplicate value 
1. maintain two pointers i & j
2. i traverses the array
3. whenever nums[i] != nums[j], increment j & copy nums[i] to nums[j]
    
      j ↘️   i
    [ 0, 0, 3, 3, 5, 6, 6, 6 ]   in this case move the j to one position next and copy the value.
TC:
    - O(n) single traversal
SC:
    - O(1) in-place