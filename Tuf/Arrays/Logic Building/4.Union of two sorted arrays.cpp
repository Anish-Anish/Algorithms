
4. Union of two sorted arrays

Given two sorted arrays nums1 and nums2, return an array that contains the union of these two arrays.
The elements in the union must be in ascending order.

The union of two arrays is an array where all values are distinct and are present in either the first array, 
the second array, or both.


Example 1

    Input: nums1 = [1, 2, 3, 4, 5], nums2 = [1, 2, 7]
    Output: [1, 2, 3, 4, 5, 7]

    Explanation: The elements 1, 2 are common to both, 3, 4, 5 are from nums1 and 7 is from nums2

Example 2

    Input: nums1 = [3, 4, 6, 7, 9, 9], nums2 = [1, 5, 7, 8, 8]
    Output: [1, 3, 4, 5, 6, 7, 8, 9]

    Explanation: The element 7 is common to both, 3, 4, 6, 9 are from nums1 and 1, 5, 8 is from nums2

Example 3

    Input: nums1 = [3, 4, 4, 4], nums2 = [6, 7, 7]
    Output: [3, 4, 6, 7]


Constraints

    1 <= nums1.length, nums2.length <= 1000
    -104 <= nums1[i] , nums2[i] <= 104
    Both nums1 and nums2 are sorted in non-decreasing order


======================================================

Brute:

class Solution {
   public:
    vector<int> unionArray(vector<int>& nums1, vector<int>& nums2) {
        set<int> st;
        vector<int> unions;

        int n1 = nums1.size();

        int n2 = nums2.size();

        for (int i = 0; i < n1; i++) {
            st.insert(nums1[i]);
        }

        for (int i = 0; i < n2; i++) {
            st.insert(nums2[i]);
        }

        for (auto it : st) {
            unions.push_back(it);
        }

        return unions;
    }
};


TC:
    - O(n1 log n) + O(n2 log n) for inserting elements into the set
    - O(n1 + n2) for traversing both arrays
SC:
    - O(n1 + n2) + O(n1 + n2) for the set and result vector

======================================================

Brute 2:

Approach: visited array

vector<int> unionOfArrays(vector<int>& nums1, vector<int>& nums2) {
    const int OFFSET = 10000;     // constraints 10^4 
    vector<bool> visited(20001, false);     // to store visited elements from 
                                           // both arrays including 0 so size is 20001 
    vector<int> result;


    for (int x : nums1) {
        visited[x + OFFSET] = true;     
    }

    for (int x : nums2) {
        visited[x + OFFSET] = true;
    }

    for (int i = 0; i < visited.size(); i++) {
        if (visited[i]) {
            result.push_back(i - OFFSET);
        }
    }

    return result;
}

-----
example:  x = -3000

You compute:
    index = x + OFFSET
    index = -3000 + 10000
    index = 7000

So you store: visited[7000] = true;

Later, when reading the array back:
result.push_back(i - OFFSET);
             = 7000 - 10000
             = -3000

======================================================

Optimal:

Approach: 2 pointers

class Solution {
   public:
    vector<int> unionArray(vector<int>& nums1, vector<int>& nums2) {
        int i = 0, j = 0;

        int n1 = nums1.size();

        int n2 = nums2.size();

        vector<int> unions;
        while (i < n1 && j < n2) {
            if (nums1[i] <= nums2[j]) {
                if (unions.size() == 0 || unions.back() != nums1[i]) {
                    unions.push_back(nums1[i]);
                }
                i++;
            } else {
                if (unions.size() == 0 || unions.back() != nums2[j]) {
                    unions.push_back(nums2[j]);
                }
                j++;
            }
        }

        while (i < n1) {
            if (unions.back() != nums1[i]) {
                unions.push_back(nums1[i]);
            }
            i++;
        }

        while (j < n2) {
            if (unions.back() != nums2[j]) {
                unions.push_back(nums2[j]);
            }
            j++;
        }
        return unions;
    }
};


Steps:
1. Initialize two pointers i and j to traverse nums1 and nums2 respectively
2. Compare elements at nums1[i] and nums2[j]
3. If nums1[i] is smaller or equal, check if its not already in the result vector and add it, then increment i
4. If nums2[j] is smaller, check if its not already in the result vector and add it, then increment j
5. After one of the arrays is fully traversed, add remaining elements from the other array to the result vector
6. Return the result vector


TC:
    - O(n1 + n2) for traversing both arrays
SC:
    - O(1) extra space (excluding the result vector)
    