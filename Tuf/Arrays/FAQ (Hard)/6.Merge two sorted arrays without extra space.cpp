Merge two sorted arrays without extra space

Given two integer arrays nums1 and nums2.
Both arrays are sorted in non-decreasing order.

Merge both the arrays into a single array sorted in non-decreasing order.


The final sorted array should be stored inside the array nums1 
and it should be done in-place.


nums1 has a length of m + n, where the first m elements denote the 
elements of nums1 and rest are 0s.

nums2 has a length of n.

Example 1

    Input: nums1 = [-5, -2, 4, 5], nums2 = [-3, 1, 8]

    Output: [-5, -3, -2, 1, 4, 5, 8]

    Explanation:
    The merged array is: [-5, -3, -2, 1, 4, 5, 8], 
    where [-5, -2, 4, 5] are from nums1 and [-3, 1, 8] are from nums2

Example 2

    Input: nums1 = [0, 2, 7, 8], nums2 = [-7, -3, -1]

    Output: [-7, -3, -1, 0, 2, 7, 8]

    Explanation:

    The merged array is: [-7, -3, -1, 0, 2, 7, 8], where [0, 2, 7, 8] are from nums1 and [-7, -3, -1] are from nums2


Constraints

n == nums2.length.
m + n == nums1.length.
0 <= n, m <= 1000
-104 <= nums1[i], nums2[i] <= 104
Both nums1 and nums2 are sorted in non-decreasing order.


=======================================================================


Brute:

Approach: loops


class Solution {
   public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        vector<int> merged(m + n);
        int left = 0;
        int right = 0;
        int index = 0;

        while (left < m && right < n) {
            if (nums1[left] <= nums2[right]) {
                merged[index++] = nums1[left++];
            } else {
                merged[index++] = nums2[right++];
            }
        }

        while (left < m) {
            merged[index++] = nums1[left++];
        }

        while (right < n) {
            merged[index++] = nums2[right++];
        }

        for (int i = 0; i < m + n; i++) {
            nums1[i] = merged[i];
        }
    }
};



TC: O(N+M) + O(N+m)
    - O(N+M) is for copying the elements from nums1[] and nums2[] to the third array
    - another O(N+M) is for filling back nums1[].

SC: O(N+M)
    - using an extra array of size N+M.


----------------------------------------------------------------------

Optimal - I 

Approach: 2 pointers + sorting

class Solution {
   public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        
        int left = m - 1;

        int right = 0;

        while (left >= 0 && right < n) {
            if (nums1[left] > nums2[right]) {
                swap(nums1[left], nums2[right]);
                left--, right++;
            } else
                break;
        }

        sort(nums1.begin() + 0, nums1.begin() + m);

        sort(nums2.begin(), nums2.end());

        for (int i = m; i < m + n; i++) {
            nums1[i] = nums2[i - m];
        }
    }
};



TC: O(min(N, M)) + O(NxlogN) + O(MxlogM) + O(N)
    - O(min(N,M)) is for swapping the elements
    - O(N) is for merging the array back
    - O(NxlogN) + O(MxlogM) is for sorting


SC: O(1)


--------------------------------------------------------------------------------------

Optimal - II

Approach: Gap method -> from SHELL SORT algorithm

class Solution {
   public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        int len = n + m;

        int gap = (len / 2) + (len % 2);

        while (gap > 0) {
            int left = 0;
            int right = left + gap;

            while (right < len) {

                if (left < m && right >= m) {
                    swapIfGreater(nums1, nums2, left, right - m);
                } else if (left >= m) {
                    swapIfGreater(nums2, nums2, left - m, right - m);
                }

                else {
                    swapIfGreater(nums1, nums1, left, right);
                }

                left++, right++;
            }

            if (gap == 1) break;
            gap = (gap / 2) + (gap % 2);
        }

        for (int i = m; i < m + n; i++) {
            nums1[i] = nums2[i - m];
        }
    }

   private:
    void swapIfGreater(vector<int>& arr1, vector<int>& arr2, int idx1, int idx2) {
        if (arr1[idx1] > arr2[idx2]) {
            swap(arr1[idx1], arr2[idx2]);
        }
    }
};


Intution:
Input
    nums1 = [1, 5, 9, 0, 0, 0]
    m = 3

    nums2 = [2, 3, 8]
    n = 3

Think of them as one array:

    Index : 0  1  2  3  4  5
    Value : 1  5  9  2  3  8

where indices 0-2 belong to nums1 and 3-5 belong to nums2.

Gap = 3
len = 6
gap = ceil(6/2) = 3
left=0, right=3

Compare:

    1  vs  2

No swap.

[1,5,9] [2,3,8]
left=1, right=4

Compare:

    5 vs 3

Swap.

nums1 = [1,3,9]
nums2 = [2,5,8]

Combined:

1 3 9 2 5 8
left=2, right=5

Compare:

    9 vs 8

Swap.

nums1 = [1,3,8]
nums2 = [2,5,9]

Combined:

1 3 8 2 5 9

Gap becomes:

gap = ceil(3/2) = 2
Gap = 2

Current:

1 3 8 2 5 9
left=0, right=2
1 vs 8

No swap.

left=1, right=3
3 vs 2

Swap.

nums1 = [1,2,8]
nums2 = [3,5,9]

Combined:

1 2 8 3 5 9
left=2, right=4
8 vs 5

Swap.

nums1 = [1,2,5]
nums2 = [3,8,9]

Combined:

1 2 5 3 8 9
left=3, right=5

Both inside nums2

3 vs 9

No swap.

Gap becomes:

gap = ceil(2/2)=1
Gap = 1

Current:

1 2 5 3 8 9

Now compare adjacent elements.

left=0,right=1
1 vs 2

No swap.

left=1,right=2
2 vs 5

No swap.

left=2,right=3
5 vs 3

Swap.

nums1 = [1,2,3]
nums2 = [5,8,9]

Combined:

1 2 3 5 8 9
left=3,right=4
5 vs 8

No swap.

left=4,right=5
8 vs 9

No swap.

Now arrays are:

nums1 = [1,2,3]
nums2 = [5,8,9]

Finally copy nums2 into the empty positions of nums1:

nums1 = [1,2,3,5,8,9]
Intuition

Notice how:

Gap 3 -> moves very large elements quickly
Gap 2 -> fixes medium-distance disorder
Gap 1 -> final adjacent corrections

Exactly like Shell Sort.

A good way to visualize it is:

1 5 9 2 3 8
|-----|   gap=3

1 3 8 2 5 9

|---|      gap=2

1 2 5 3 8 9

|-|        gap=1

1 2 3 5 8 9

The gap keeps shrinking until the entire virtual array becomes sorted.


TC: O(log(N+M) x (N+M))
    
SC: O(1)

--------------------------------------------------------------------------------------



Optimal: 3

Approach: 3-pointers


class Solution {
   public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        
        int i = m - 1;

        int j = n - 1;

        int ind = n + m - 1;

        while (j >= 0) {
            if (i >= 0 && nums1[i] >= nums2[j]) {
                nums1[ind] = nums1[i];

                ind--, i--;
            }

            else {
                nums1[ind] = nums2[j];

                ind--, j--;
            }
        }

        return;
    }
};

Observations:
- Start comparing elements from the end of both arrays.
- Pick the larger element and place it at the current last available
  position in the first array.
- Move the pointer of the array from which the element was taken one step back.
- Repeat this process until all elements from the second array are placed.
- The first array now contains all elements in sorted order.


TC: O(N + M)

SC: O(1)