Intersection of two sorted arrays

Given two sorted arrays, nums1 and nums2, return an array containing the intersection of these two arrays. 
Each element in the result must appear as many times as it appears in both arrays.
The intersection of two arrays is an array where all values are present in both arrays.


Example 1

    Input: nums1 = [1, 2, 2, 3, 5], nums2 = [1, 2, 7]
    Output: [1, 2]

    Explanation: The elements 1, 2 are the only elements present in both nums1 and nums2

Example 2

    Input: nums1 = [1, 2, 2, 3, 3, 3], nums2 = [2, 3, 3, 4, 5, 7]
    Output: [2, 3, 3]

    Explanation:
        The element 2 appears in both arrays only one time.
        The element 3 appears in both arrays two times so we add element 3 equal to its number of occurrences.

Example 3

    Input: nums1 = [-45, -45, 0, 0, 2], nums2 = [-50, -45, 0, 0, 5, 7]
    Output: [-45, 0, 0]


Constraints

    1 <= nums1.length, nums2.length <= 1000
    -104 <= nums1[i], nums2[i] <= 104
    Both nums1 and nums2 are sorted in non-decreasing order.


======================================================

Brute:

Approach :  using nested loops & visited array

nums1 = [1, 2, 2, 3, 3, 3]

nums2 = [2, 3, 3, 4, 5, 7]    -> see here 3 is repeated 2 times, 
                                 but we dont want to add it again so visited array.


class Solution {
   public:
    vector<int> intersectionArray(vector<int>& nums1, vector<int>& nums2) {
        int n1 = nums1.size();
        int n2 = nums2.size();

        vector<int> ans;
        vector<int> vis(n2, 0);
        for (int i = 0; i < n1; i++) {
            for (int j = 0; j < n2; j++) {
                if (nums1[i] == nums2[j] && vis[j] == 0) {
                    vis[j] = 1;
                    ans.push_back(nums1[i]);
                    break;
                }
                if (nums2[j] > nums1[i]) break;
            }
        }

        return ans;
    }
};



Steps:
    1. Initialize a result vector ans to store the intersection elements
    2. Create a visited array vis to keep track of elements in nums2 that have already been added to the result
    3. Traverse through each element in nums1
    4. For each element in nums1, traverse through nums2 to find a matching element that has not been visited
    5. If a match is found, mark it as visited and add it to the result vector
    6. If the current element in nums2 exceeds the current element in nums1, break the inner loop to optimize the search
    7. Return the result vector containing the intersection


TC:
    - O(n1 * n2) in the worst case for traversing both arrays
SC:
    - O(n2) for the visited array


======================================================

Optimal:

Approach :  two pointers


class Solution {
   public:
    vector<int> intersectionArray(vector<int>& nums1, vector<int>& nums2) {
        int n1 = nums1.size();

        int n2 = nums2.size();

        int i = 0, j = 0;

        vector<int> ans;

        while (i < n1 && j < n2) {
            if (nums1[i] < nums2[j]) {
                i++;
            } else if (nums1[i] > nums2[j]) {
                j++;
            } else {
                ans.push_back(nums1[i]);
                i++;
                j++;
            }
        }

        return ans;
    }
};


Steps:
1. Initialize two pointers i and j to traverse nums1 and nums2 respectively
2. While both pointers are within the bounds of their respective arrays:
    - If the element at nums1[i] is less than nums2[j], increment pointer i
    - If the element at nums1[i] is greater than nums2[j], increment pointer j
    - If the elements are equal, add the element to the result vector and increment both pointers
3. Return the result vector containing the intersection



TC:
    - O(n1 + n2) for traversing both arrays
SC:
    - O(1) no extra space (excluding the result vector)